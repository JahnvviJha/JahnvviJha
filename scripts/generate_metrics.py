#!/usr/bin/env python3
"""Generate dark & light GitHub engineering snapshot SVGs from the live GitHub API.

- Uses only the Python standard library so CI stays fast and dependency-free.
- Queries an explicit 1-year rolling window in the configured timezone
  (default: Asia/Kolkata / IST) so late-night/early-morning commits are not
  dropped when running inside UTC CI runners.
- Builds activity totals and the 20-week cadence additively from GitHub's
  per-repository contribution nodes, strictly excluding forks, archived repos,
  private repos, bots (never attributed to user commit nodes), and the special
  profile README repository.
- Paginates public repositories and contribution collections so counts are not
  silently truncated past 100 items.
- Retries transient API errors, validates payload completeness before rendering,
  and writes SVGs atomically so failed/incomplete responses cannot overwrite
  valid metrics.
- Stores a canonical metrics hash and last-change date inside each SVG and skips
  rewriting when no underlying metric changed (zero unnecessary daily commits),
  while writing refresh status to stdout, optional JSON status path, and
  GITHUB_STEP_SUMMARY.
"""

from __future__ import annotations

import datetime as dt
import hashlib
import html
import http.client
import json
import os
import pathlib
import re
import sys
import time
import urllib.error
import urllib.request

USERNAME = os.environ.get("GH_USERNAME", "JahnvviJha")
TIMEZONE_NAME = os.environ.get("GH_TIMEZONE", "Asia/Kolkata")
ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

MAX_RETRIES = 3
RETRYABLE_HTTP_CODES = {429, 500, 502, 503, 504}

LANG_COLORS_DARK = {
    "JavaScript": "#818CF8",
    "TypeScript": "#A78BFA",
    "Python": "#38BDF8",
    "HTML": "#F472B6",
    "CSS": "#C084FC",
    "Java": "#FBBF24",
    "Shell": "#34D399",
}

LANG_COLORS_LIGHT = {
    "JavaScript": "#4F46E5",
    "TypeScript": "#7C3AED",
    "Python": "#0284C7",
    "HTML": "#DB2777",
    "CSS": "#9333EA",
    "Java": "#D97706",
    "Shell": "#059669",
}

CONTRIBUTIONS_QUERY = """
query($login: String!, $from: DateTime!, $to: DateTime!) {
  user(login: $login) {
    id
    login
    contributionsCollection(from: $from, to: $to) {
      startedAt
      endedAt
      totalCommitContributions
      totalPullRequestContributions
      totalPullRequestReviewContributions
      totalIssueContributions
      totalRepositoryContributions
      restrictedContributionsCount
      contributionCalendar {
        totalContributions
        weeks {
          firstDay
          contributionDays {
            date
            contributionCount
          }
        }
      }
      commitContributionsByRepository(maxRepositories: 100) {
        repository {
          name
          isFork
          isArchived
          isPrivate
          owner { login }
        }
        contributions(first: 100) {
          totalCount
          pageInfo { hasNextPage endCursor }
          nodes {
            occurredAt
            commitCount
          }
        }
      }
      repositoryContributions(first: 100) {
        totalCount
        pageInfo { hasNextPage endCursor }
        nodes {
          occurredAt
          repository {
            name
            isFork
            isArchived
            isPrivate
            owner { login }
          }
        }
      }
      pullRequestContributions(first: 100) {
        totalCount
        pageInfo { hasNextPage endCursor }
        nodes {
          occurredAt
          pullRequest {
            repository {
              name
              isFork
              isArchived
              isPrivate
              owner { login }
            }
          }
        }
      }
      issueContributions(first: 100) {
        totalCount
        pageInfo { hasNextPage endCursor }
        nodes {
          occurredAt
          issue {
            repository {
              name
              isFork
              isArchived
              isPrivate
              owner { login }
            }
          }
        }
      }
      pullRequestReviewContributions(first: 100) {
        totalCount
        pageInfo { hasNextPage endCursor }
        nodes {
          occurredAt
          pullRequestReview {
            repository {
              name
              isFork
              isArchived
              isPrivate
              owner { login }
            }
          }
        }
      }
    }
  }
}
"""

REPOS_QUERY = """
query($login: String!, $cursor: String) {
  user(login: $login) {
    repositories(first: 100, privacy: PUBLIC, isFork: false, after: $cursor) {
      totalCount
      pageInfo { hasNextPage endCursor }
      nodes {
        name
        isArchived
        isFork
        isPrivate
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          totalCount
          totalSize
          edges {
            size
            node { name }
          }
        }
      }
    }
  }
}
"""

HASH_RE = re.compile(r"<!--\s*metrics-hash:([0-9a-f]{64})\s*-->")
CHANGED_COMMENT_RE = re.compile(r"<!--\s*metrics-changed:(\d{4}-\d{2}-\d{2})\s*-->")
CHANGED_TEXT_RE = re.compile(r"(?:last change|metrics changed)\s+(\d{4}-\d{2}-\d{2})")
REPO_COUNT_RE = re.compile(r">PROJECT REPOS</text><text[^>]*>(\d+)</text>")
LANG_PCT_RE = re.compile(r">([0-9]+\.[0-9]+)%</text>")


def load_timezone(tz_name: str) -> tuple[dt.tzinfo, str]:
    key = tz_name.strip()
    if key.upper() in ("UTC", "Z"):
        return dt.timezone.utc, "UTC"
    if key in ("Asia/Kolkata", "Asia/Calcutta", "IST"):
        return dt.timezone(dt.timedelta(hours=5, minutes=30), name="IST"), "IST"
    try:
        from zoneinfo import ZoneInfo

        return ZoneInfo(key), key
    except Exception:
        print(
            f"WARNING: Unknown timezone '{key}'; falling back to UTC.",
            file=sys.stderr,
        )
        return dt.timezone.utc, "UTC"


def compute_window(now_utc: dt.datetime, tz: dt.tzinfo) -> tuple[str, str, dt.datetime, dt.datetime]:
    """Compute a strictly <= 365-day rolling window ending at end-of-today in `tz`."""
    now_local = now_utc.astimezone(tz)
    to_local = now_local.replace(hour=23, minute=59, second=59, microsecond=0)
    from_local = to_local - dt.timedelta(days=365) + dt.timedelta(seconds=1)
    from_utc = from_local.astimezone(dt.timezone.utc)
    to_utc = to_local.astimezone(dt.timezone.utc)
    return (
        from_utc.strftime("%Y-%m-%dT%H:%M:%SZ"),
        to_utc.strftime("%Y-%m-%dT%H:%M:%SZ"),
        from_local,
        to_local,
    )


def graphql_request(token: str, query: str, variables: dict) -> dict:
    payload = json.dumps({"query": query, "variables": variables}).encode("utf-8")
    last_err: Exception | None = None

    for attempt in range(1, MAX_RETRIES + 1):
        req = urllib.request.Request(
            "https://api.github.com/graphql",
            data=payload,
            headers={
                "Authorization": f"Bearer {token}",
                "User-Agent": "JahnvviJha-Profile-Metrics",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                if resp.status != 200:
                    raise RuntimeError(f"Unexpected HTTP status {resp.status} from GitHub GraphQL API")
                raw = resp.read().decode("utf-8")
            data = json.loads(raw)
            if not isinstance(data, dict):
                raise RuntimeError("GitHub GraphQL API returned non-object JSON payload.")
            if data.get("errors"):
                raise RuntimeError(f"GraphQL errors: {data['errors']}")
            if not isinstance(data.get("data"), dict):
                raise RuntimeError("GitHub GraphQL API response missing 'data' object.")
            return data["data"]
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", errors="replace")[:300]
            last_err = RuntimeError(f"HTTP {exc.code} from GitHub GraphQL API: {body}")
            if exc.code not in RETRYABLE_HTTP_CODES or attempt == MAX_RETRIES:
                raise last_err from exc
        except (urllib.error.URLError, TimeoutError, http.client.IncompleteRead, json.JSONDecodeError) as exc:
            last_err = RuntimeError(f"Network/JSON error contacting GitHub GraphQL API: {exc}")
            if attempt == MAX_RETRIES:
                raise last_err from exc

        delay = 2 ** attempt
        print(
            f"Transient API failure (attempt {attempt}/{MAX_RETRIES}): {last_err}. Retrying in {delay}s...",
            file=sys.stderr,
        )
        time.sleep(delay)

    raise RuntimeError(f"GitHub GraphQL request failed after {MAX_RETRIES} attempts: {last_err}")


def fetch_paginated_connection(token: str, field_name: str, inner_selection: str, login: str, from_iso: str, to_iso: str, first_page: dict) -> list[dict]:
    nodes = list(first_page.get("nodes") or [])
    page_info = first_page.get("pageInfo") or {}
    while page_info.get("hasNextPage"):
        cursor = page_info.get("endCursor")
        if not cursor:
            raise RuntimeError(f"Pagination cursor missing for {field_name}.")
        q = f"""
        query($login: String!, $from: DateTime!, $to: DateTime!, $cursor: String!) {{
          user(login: $login) {{
            contributionsCollection(from: $from, to: $to) {{
              {field_name}(first: 100, after: $cursor) {{
                pageInfo {{ hasNextPage endCursor }}
                nodes {{
                  {inner_selection}
                }}
              }}
            }}
          }}
        }}
        """
        data = graphql_request(
            token,
            q,
            {"login": login, "from": from_iso, "to": to_iso, "cursor": cursor},
        )
        conn = ((data.get("user") or {}).get("contributionsCollection") or {}).get(field_name)
        if not isinstance(conn, dict):
            raise RuntimeError(f"Missing paginated response for {field_name}.")
        nodes.extend(conn.get("nodes") or [])
        page_info = conn.get("pageInfo") or {}
    return nodes


def fetch_all_public_repos(token: str, login: str) -> dict:
    all_nodes: list[dict] = []
    cursor: str | None = None
    total_count: int | None = None

    while True:
        data = graphql_request(token, REPOS_QUERY, {"login": login, "cursor": cursor})
        user = data.get("user")
        if not isinstance(user, dict) or not isinstance(user.get("repositories"), dict):
            raise RuntimeError("Missing 'user.repositories' in GitHub GraphQL response.")
        repos_conn = user["repositories"]
        if total_count is None:
            total_count = int(repos_conn.get("totalCount") or 0)
        all_nodes.extend(repos_conn.get("nodes") or [])
        page_info = repos_conn.get("pageInfo") or {}
        if not page_info.get("hasNextPage"):
            break
        cursor = page_info.get("endCursor")
        if not cursor:
            raise RuntimeError("Pagination cursor missing for repositories query.")

    return {"totalCount": total_count or len(all_nodes), "nodes": all_nodes}


def fetch_github_data(token: str, from_iso: str, to_iso: str, username: str = USERNAME) -> dict:
    data = graphql_request(
        token,
        CONTRIBUTIONS_QUERY,
        {"login": username, "from": from_iso, "to": to_iso},
    )
    user = data.get("user")
    if not isinstance(user, dict):
        raise RuntimeError(f"GitHub user '{username}' not found or null in GraphQL response.")

    cc = user.get("contributionsCollection")
    if not isinstance(cc, dict):
        raise RuntimeError("Missing 'contributionsCollection' in GraphQL response.")

    # Paginate non-commit contribution connections if any exceed 100 items.
    for field_name, inner_sel in (
        (
            "repositoryContributions",
            "occurredAt repository { name isFork isArchived isPrivate owner { login } }",
        ),
        (
            "pullRequestContributions",
            "occurredAt pullRequest { repository { name isFork isArchived isPrivate owner { login } } }",
        ),
        (
            "issueContributions",
            "occurredAt issue { repository { name isFork isArchived isPrivate owner { login } } }",
        ),
        (
            "pullRequestReviewContributions",
            "occurredAt pullRequestReview { repository { name isFork isArchived isPrivate owner { login } } }",
        ),
    ):
        conn = cc.get(field_name)
        if isinstance(conn, dict) and (conn.get("pageInfo") or {}).get("hasNextPage"):
            cc[field_name] = {
                "totalCount": conn.get("totalCount", 0),
                "pageInfo": {"hasNextPage": False, "endCursor": None},
                "nodes": fetch_paginated_connection(
                    token, field_name, inner_sel, username, from_iso, to_iso, conn
                ),
            }

    # Guard against silent truncation in commitContributionsByRepository.
    commit_repos = cc.get("commitContributionsByRepository") or []
    if len(commit_repos) >= 100:
        raise RuntimeError(
            "commitContributionsByRepository reached 100-repo cap; pagination required."
        )
    for entry in commit_repos:
        c_info = (entry.get("contributions") or {}).get("pageInfo") or {}
        if c_info.get("hasNextPage"):
            repo_name = (entry.get("repository") or {}).get("name", "unknown")
            raise RuntimeError(
                f"Commit contributions for '{repo_name}' exceeded 100 days; pagination required."
            )

    user["repositories"] = fetch_all_public_repos(token, username)
    return user


def is_excluded_repo(repo_meta: dict | None, username: str) -> tuple[bool, str | None]:
    if not isinstance(repo_meta, dict):
        return True, "unknown"
    if repo_meta.get("isFork"):
        return True, "fork"
    if repo_meta.get("isArchived"):
        return True, "archived"
    if repo_meta.get("isPrivate"):
        return True, "private"
    owner_login = ((repo_meta.get("owner") or {}).get("login") or "").lower()
    repo_name = (repo_meta.get("name") or "").lower()
    if owner_login == username.lower() and repo_name == username.lower():
        return True, "profile_repo"
    return False, None


def to_local_date(timestamp_iso: str, tz: dt.tzinfo) -> str:
    parsed = dt.datetime.fromisoformat(timestamp_iso.replace("Z", "+00:00"))
    return parsed.astimezone(tz).strftime("%Y-%m-%d")


def compute_metrics(
    user: dict,
    tz: dt.tzinfo | None = None,
    username: str = USERNAME,
) -> tuple[dict, dict]:
    if tz is None:
        tz, _ = load_timezone(TIMEZONE_NAME)

    cc = user.get("contributionsCollection")
    if not isinstance(cc, dict):
        raise ValueError("Missing contributionsCollection.")
    cal = cc.get("contributionCalendar")
    if not isinstance(cal, dict):
        raise ValueError("Missing contributionCalendar.")
    weeks = cal.get("weeks")
    if not isinstance(weeks, list) or not (50 <= len(weeks) <= 54):
        raise ValueError(f"Unexpected contribution calendar week count: {len(weeks) if isinstance(weeks, list) else 'invalid'}.")

    repos = user.get("repositories")
    if not isinstance(repos, dict) or not isinstance(repos.get("nodes"), list):
        raise ValueError("Missing repositories.nodes.")

    excluded = {
        "profile_repo_commits": 0,
        "profile_repo_created": 0,
        "profile_repo_count": 0,
        "archived_repos": 0,
        "archived_contributions": 0,
        "fork_contributions": 0,
        "private_contributions": 0,
        "truncated_language_repos": [],
    }

    lang_bytes: dict[str, int] = {}
    project_repo_count = 0
    for node in repos["nodes"]:
        if node.get("name", "").lower() == username.lower():
            excluded["profile_repo_count"] += 1
            continue
        if node.get("isFork"):
            continue
        if node.get("isArchived"):
            excluded["archived_repos"] += 1
            continue
        project_repo_count += 1
        langs_conn = node.get("languages") or {}
        if int(langs_conn.get("totalCount") or 0) > 10:
            excluded["truncated_language_repos"].append(node.get("name"))
        for edge in langs_conn.get("edges") or []:
            name = (edge.get("node") or {}).get("name")
            if name:
                lang_bytes[name] = lang_bytes.get(name, 0) + int(edge["size"])

    total_bytes = sum(lang_bytes.values())
    if total_bytes <= 0:
        raise ValueError("Computed zero total language bytes across public project repositories.")

    sorted_langs = sorted(lang_bytes.items(), key=lambda kv: kv[1], reverse=True)
    top_langs = [
        {"name": name, "bytes": size, "pct": round(100.0 * size / total_bytes, 1)}
        for name, size in sorted_langs[:5]
    ]
    shown_bytes = sum(item["bytes"] for item in top_langs)
    other_bytes = total_bytes - shown_bytes
    if other_bytes > 0 and len(sorted_langs) > 5:
        top_langs.append(
            {"name": "Other", "bytes": other_bytes, "pct": round(100.0 * other_bytes / total_bytes, 1)}
        )

    # Build calendar day buckets additively from included project contributions only.
    all_calendar_days = {
        d["date"] for w in weeks for d in w.get("contributionDays") or []
    }
    if not all_calendar_days:
        raise ValueError("Contribution calendar returned zero days.")

    daily_included: dict[str, int] = {day: 0 for day in all_calendar_days}

    def record_excluded(reason: str | None, count: int, kind: str = "other") -> None:
        if reason == "profile_repo":
            if kind == "commit":
                excluded["profile_repo_commits"] += count
            elif kind == "repo":
                excluded["profile_repo_created"] += count
        elif reason == "archived":
            excluded["archived_contributions"] += count
        elif reason == "fork":
            excluded["fork_contributions"] += count
        elif reason == "private":
            excluded["private_contributions"] += count

    # 1. Commit contributions (occurredAt is already date-bucketed in author's TZ by GitHub).
    included_commits = 0
    for entry in cc.get("commitContributionsByRepository") or []:
        repo_meta = entry.get("repository")
        excl, reason = is_excluded_repo(repo_meta, username)
        contrib_conn = entry.get("contributions") or {}
        nodes = contrib_conn.get("nodes") or []
        total_entry = int(contrib_conn.get("totalCount") or 0)
        if excl:
            record_excluded(reason, total_entry, kind="commit")
            continue
        if nodes:
            for item in nodes:
                cnt = int(item.get("commitCount") or 0)
                cdate = (item.get("occurredAt") or "")[:10]
                if cdate in daily_included:
                    daily_included[cdate] += cnt
                    included_commits += cnt
        else:
            included_commits += total_entry

    # 2. Repository creation contributions (occurredAt is an exact UTC timestamp -> convert to `tz`).
    included_repos_created = 0
    for item in (cc.get("repositoryContributions") or {}).get("nodes") or []:
        repo_meta = item.get("repository")
        excl, reason = is_excluded_repo(repo_meta, username)
        if excl:
            record_excluded(reason, 1, kind="repo")
            continue
        rdate = to_local_date(item["occurredAt"], tz)
        if rdate in daily_included:
            daily_included[rdate] += 1
            included_repos_created += 1

    # 3. PR, Issue, and PR review contributions (exact UTC timestamps -> convert to `tz`).
    included_prs = 0
    for field_name, wrapper_key in (
        ("pullRequestContributions", "pullRequest"),
        ("issueContributions", "issue"),
        ("pullRequestReviewContributions", "pullRequestReview"),
    ):
        for item in (cc.get(field_name) or {}).get("nodes") or []:
            repo_meta = (item.get(wrapper_key) or {}).get("repository")
            excl, reason = is_excluded_repo(repo_meta, username)
            if excl:
                record_excluded(reason, 1)
                continue
            odate = to_local_date(item["occurredAt"], tz)
            if odate in daily_included:
                daily_included[odate] += 1
                if field_name == "pullRequestContributions":
                    included_prs += 1

    # Summarize adjusted weekly totals (20 most recent calendar weeks) and active days.
    weekly_all = []
    adjusted_total = 0
    adjusted_active_days = 0
    for w in weeks:
        w_total = 0
        for d in w.get("contributionDays") or []:
            cnt = daily_included.get(d["date"], 0)
            w_total += cnt
            adjusted_total += cnt
            if cnt > 0:
                adjusted_active_days += 1
        weekly_all.append(w_total)

    weekly_totals = weekly_all[-20:]
    if len(weekly_totals) != 20:
        raise ValueError(f"Expected 20 weekly buckets, got {len(weekly_totals)}.")

    metrics = {
        "total_contributions": adjusted_total,
        "commits": included_commits,
        "repos_created": included_repos_created,
        "prs": included_prs,
        "public_repos": project_repo_count,
        "active_days": adjusted_active_days,
        "weekly_totals": weekly_totals,
        "top_langs": top_langs,
    }
    return metrics, excluded


def metrics_hash(metrics: dict) -> str:
    canonical = json.dumps(metrics, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def read_existing_svg_meta(path: pathlib.Path) -> dict:
    if not path.exists():
        return {"hash": None, "changed_date": None, "public_repos": None, "has_langs": False}
    text = path.read_text(encoding="utf-8")
    h_match = HASH_RE.search(text)
    c_match = CHANGED_COMMENT_RE.search(text) or CHANGED_TEXT_RE.search(text)
    r_match = REPO_COUNT_RE.search(text)
    l_match = LANG_PCT_RE.search(text)
    return {
        "hash": h_match.group(1) if h_match else None,
        "changed_date": c_match.group(1) if c_match else None,
        "public_repos": int(r_match.group(1)) if r_match else None,
        "has_langs": bool(l_match),
    }


def validate_against_existing(metrics: dict, prev_meta: dict) -> None:
    prev_repos = prev_meta.get("public_repos")
    if prev_repos and prev_repos > 0 and metrics["public_repos"] == 0:
        raise RuntimeError(
            f"Refusing to overwrite valid metrics: public_repos dropped from {prev_repos} to 0."
        )
    if prev_meta.get("has_langs") and not metrics["top_langs"]:
        raise RuntimeError(
            "Refusing to overwrite valid metrics: top_langs unexpectedly became empty."
        )


def render_svg(metrics: dict, theme: str, changed_date: str, digest: str, tz_label: str = "IST") -> str:
    if theme == "dark":
        bg1, bg2 = "#0A0F1F", "#111831"
        border = "#334155"
        card_bg = "#0F172A"
        card_border = "#1E293B"
        eyebrow = "#A5B4FC"
        title = "#F8FAFC"
        value_col = "#F1F5F9"
        muted = "#94A3B8"
        subtle = "#64748B"
        bar_track = "#1E293B"
        bar_zero = "#1E293B"
        bar_hi = "#A78BFA"
        bar_mid = "#6366F1"
        bar_lo = "#3730A3"
        colors = LANG_COLORS_DARK
    else:
        bg1, bg2 = "#F8FAFC", "#EEF2FF"
        border = "#CBD5E1"
        card_bg = "#FFFFFF"
        card_border = "#E2E8F0"
        eyebrow = "#4338CA"
        title = "#0F172A"
        value_col = "#0F172A"
        muted = "#475569"
        subtle = "#64748B"
        bar_track = "#E2E8F0"
        bar_zero = "#E2E8F0"
        bar_hi = "#7C3AED"
        bar_mid = "#4F46E5"
        bar_lo = "#818CF8"
        colors = LANG_COLORS_LIGHT

    tiles = [
        ("CONTRIBUTIONS", str(metrics["total_contributions"]), "project repos (1y)"),
        ("COMMITS", str(metrics["commits"]), "default branches"),
        ("PROJECT REPOS", str(metrics["public_repos"]), f"{metrics['repos_created']} created (1y)"),
        ("ACTIVE DAYS", str(metrics["active_days"]), "coding days (1y)"),
    ]
    tile_svgs = []
    for idx, (label, val, sub) in enumerate(tiles):
        x = 34 + idx * 140
        tile_svgs.append(
            f'<g transform="translate({x}, 54)">'
            f'<rect width="128" height="84" rx="10" fill="{card_bg}" stroke="{card_border}" stroke-width="1"/>'
            f'<text x="14" y="24" fill="{subtle}" font-size="9.5" font-weight="600" letter-spacing="0.85" class="mono">{html.escape(label)}</text>'
            f'<text x="14" y="56" fill="{value_col}" font-size="28" font-weight="700" class="sans">{html.escape(val)}</text>'
            f'<text x="14" y="73" fill="{muted}" font-size="10" class="sans">{html.escape(sub)}</text>'
            f'</g>'
        )

    weekly = metrics["weekly_totals"]
    max_w = max(weekly) if weekly else 1
    max_w = max(max_w, 1)
    bar_svgs = []
    bar_w = 21
    gap = 5.4
    base_y = 230
    max_h = 48
    for i, count in enumerate(weekly):
        bx = 48 + i * (bar_w + gap)
        if count == 0:
            bh = 5
            col = bar_zero
        else:
            bh = max(8, int(round(max_h * (count / max_w))))
            ratio = count / max_w
            col = bar_hi if ratio >= 0.65 else (bar_mid if ratio >= 0.3 else bar_lo)
        by = base_y - bh
        bar_svgs.append(
            f'<rect x="{bx:.1f}" y="{by}" width="{bar_w}" height="{bh}" rx="3.5" fill="{col}">'
            f'<title>{count} contributions</title></rect>'
        )

    lang_x = 626
    lang_w = 540
    seg_x = float(lang_x)
    seg_svgs = []
    legend_svgs = []
    langs = metrics["top_langs"]
    total_pct = sum(l["pct"] for l in langs) or 1.0

    for i, item in enumerate(langs):
        seg_w = (item["pct"] / total_pct) * lang_w
        if i == len(langs) - 1:
            seg_w = (lang_x + lang_w) - seg_x
        col = colors.get(item["name"], "#64748B")
        seg_svgs.append(
            f'<rect x="{seg_x:.1f}" y="102" width="{max(seg_w, 2.0):.1f}" height="14" fill="{col}"/>'
        )
        seg_x += seg_w

        col_idx = i % 2
        row_idx = i // 2
        lx = lang_x + col_idx * 265
        ly = 144 + row_idx * 29
        legend_svgs.append(
            f'<g transform="translate({lx}, {ly})">'
            f'<circle cx="5" cy="-4" r="4.5" fill="{col}"/>'
            f'<text x="16" y="0" fill="{title}" font-size="12.5" font-weight="600" class="sans">{html.escape(item["name"])}</text>'
            f'<text x="242" y="0" text-anchor="end" fill="{muted}" font-size="11.5" class="mono">{item["pct"]:.1f}%</text>'
            f'</g>'
        )

    clip_id = f"lang-bar-{theme}"
    return f"""<!-- metrics-hash:{digest} -->
<!-- metrics-changed:{html.escape(changed_date)} -->
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 264" width="1200" height="264" role="img" aria-label="GitHub engineering activity and language distribution for {html.escape(USERNAME)}">
  <defs>
    <linearGradient id="act-bg-{theme}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{bg1}"/>
      <stop offset="100%" stop-color="{bg2}"/>
    </linearGradient>
    <clipPath id="{clip_id}">
      <rect x="{lang_x}" y="102" width="{lang_w}" height="14" rx="7"/>
    </clipPath>
    <style>
      .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
      .sans {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }}
    </style>
  </defs>

  <rect width="1200" height="264" rx="14" fill="url(#act-bg-{theme})" stroke="{border}" stroke-width="1.2"/>

  <!-- Header -->
  <text x="34" y="34" fill="{eyebrow}" font-size="11" font-weight="600" letter-spacing="1.6" class="mono">GITHUB SNAPSHOT · PROJECT ACTIVITY</text>
  <text x="1166" y="34" text-anchor="end" fill="{subtle}" font-size="10.5" class="mono">@{html.escape(USERNAME)} · metrics changed {html.escape(changed_date)}</text>

  <!-- Stat tiles -->
  {''.join(tile_svgs)}

  <!-- 20-week activity spark chart -->
  <rect x="34" y="152" width="548" height="90" rx="10" fill="{card_bg}" stroke="{card_border}" stroke-width="1"/>
  <text x="48" y="170" fill="{subtle}" font-size="9.5" font-weight="600" letter-spacing="0.9" class="mono">20-WEEK PROJECT CADENCE</text>
  <text x="568" y="170" text-anchor="end" fill="{subtle}" font-size="9.5" class="mono">peak {max_w}/wk</text>
  {''.join(bar_svgs)}

  <!-- Right panel: Languages -->
  <rect x="602" y="54" width="564" height="188" rx="10" fill="{card_bg}" stroke="{card_border}" stroke-width="1"/>
  <text x="{lang_x}" y="82" fill="{subtle}" font-size="10" font-weight="600" letter-spacing="1.1" class="mono">PUBLIC REPOSITORY LANGUAGES (BY BYTE WEIGHT)</text>
  <rect x="{lang_x}" y="102" width="{lang_w}" height="14" rx="7" fill="{bar_track}"/>
  <g clip-path="url(#{clip_id})">
    {''.join(seg_svgs)}
  </g>
  {''.join(legend_svgs)}
  <text x="{lang_x}" y="228" fill="{subtle}" font-size="10" class="mono">GitHub GraphQL API · {html.escape(tz_label)} · excludes forks, archived &amp; profile repo</text>
</svg>
"""


def write_atomic(path: pathlib.Path, content: str) -> None:
    tmp_path = path.with_suffix(path.suffix + ".tmp")
    tmp_path.write_text(content, encoding="utf-8")
    os.replace(tmp_path, path)


def write_status_outputs(status_report: dict) -> None:
    status_path = os.environ.get("METRICS_STATUS_PATH", "").strip()
    if status_path:
        out = pathlib.Path(status_path)
        out.parent.mkdir(parents=True, exist_ok=True)
        write_atomic(out, json.dumps(status_report, indent=2) + "\n")

    summary_path = os.environ.get("GITHUB_STEP_SUMMARY", "").strip()
    if summary_path:
        m = status_report["metrics"]
        excl = status_report["excluded"]
        langs = ", ".join(f"{l['name']} {l['pct']:.1f}%" for l in m["top_langs"])
        lines = [
            "### Profile Metrics Refresh Summary",
            "",
            "| Field | Value |",
            "| :--- | :--- |",
            f"| **Refresh status** | `{status_report['status']}` |",
            f"| **Last successful data refresh (UTC)** | `{status_report['last_successful_refresh_utc']}` |",
            f"| **Last successful data refresh ({status_report['timezone']})** | `{status_report['last_successful_refresh_local']}` |",
            f"| **Last actual metrics change ({status_report['timezone']})** | `{status_report['last_metrics_change_date']}` |",
            f"| **Data window ({status_report['timezone']})** | `{status_report['window_local']}` |",
            f"| **Previous hash** | `{status_report['previous_hash'][:12] if status_report['previous_hash'] else 'none'}` |",
            f"| **Current hash** | `{status_report['hash'][:12]}` |",
            f"| **Contributions (1y)** | `{m['total_contributions']}` |",
            f"| **Commits (default branches)** | `{m['commits']}` |",
            f"| **Project repos** | `{m['public_repos']}` (`{m['repos_created']}` created in 1y) |",
            f"| **Active days (1y)** | `{m['active_days']}` |",
            f"| **20-week peak** | `{max(m['weekly_totals']) if m['weekly_totals'] else 0}/wk` |",
            f"| **Languages** | {langs} |",
            f"| **Excluded profile repo** | `{excl['profile_repo_count']}` repo, `{excl['profile_repo_commits']}` commits, `{excl['profile_repo_created']}` created |",
            f"| **Excluded other** | `{excl['archived_repos']}` archived repos (`{excl['archived_contributions']}` contribs), `{excl['fork_contributions']}` fork contribs, `{excl['private_contributions']}` private contribs |",
            "",
        ]
        if excl["truncated_language_repos"]:
            lines.append(
                f"> Warning: >10 languages detected in: {', '.join(excl['truncated_language_repos'])}"
            )
            lines.append("")
        with open(summary_path, "a", encoding="utf-8") as fh:
            fh.write("\n".join(lines))


def main() -> int:
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if not token:
        print("ERROR: GITHUB_TOKEN environment variable is required.", file=sys.stderr)
        return 1

    tz, tz_label = load_timezone(TIMEZONE_NAME)
    now_utc = dt.datetime.now(dt.timezone.utc)
    from_iso, to_iso, from_local, to_local = compute_window(now_utc, tz)

    user = fetch_github_data(token, from_iso, to_iso, USERNAME)
    metrics, excluded = compute_metrics(user, tz=tz, username=USERNAME)
    digest = metrics_hash(metrics)

    ASSETS.mkdir(parents=True, exist_ok=True)
    dark_path = ASSETS / "activity-card-dark.svg"
    light_path = ASSETS / "activity-card-light.svg"
    dark_meta = read_existing_svg_meta(dark_path)
    light_meta = read_existing_svg_meta(light_path)

    validate_against_existing(metrics, dark_meta)
    validate_against_existing(metrics, light_meta)

    prev_hash = dark_meta["hash"] if dark_meta["hash"] == light_meta["hash"] else None
    refresh_utc_str = now_utc.strftime("%Y-%m-%dT%H:%M:%SZ")
    refresh_local_str = now_utc.astimezone(tz).strftime("%Y-%m-%d %H:%M:%S")
    window_local = f"{from_local.strftime('%Y-%m-%d')} to {to_local.strftime('%Y-%m-%d')}"

    if dark_meta["hash"] == digest and light_meta["hash"] == digest:
        last_change = dark_meta["changed_date"] or now_utc.astimezone(tz).strftime("%Y-%m-%d")
        status_report = {
            "status": "unchanged",
            "username": USERNAME,
            "timezone": tz_label,
            "last_successful_refresh_utc": refresh_utc_str,
            "last_successful_refresh_local": refresh_local_str,
            "last_metrics_change_date": last_change,
            "window_utc": f"{from_iso} .. {to_iso}",
            "window_local": window_local,
            "previous_hash": prev_hash,
            "hash": digest,
            "metrics": metrics,
            "excluded": excluded,
        }
        write_status_outputs(status_report)
        print(
            f"Refresh OK ({refresh_utc_str} / {refresh_local_str} {tz_label}). "
            f"Metrics unchanged (hash={digest[:12]}, last metrics change={last_change}). "
            "Skipping SVG rewrite."
        )
        print("Excluded:", json.dumps(excluded))
        return 0

    changed_date = now_utc.astimezone(tz).strftime("%Y-%m-%d")
    # Render both themes completely in memory before touching disk.
    rendered = {
        dark_path: render_svg(metrics, "dark", changed_date, digest, tz_label=tz_label),
        light_path: render_svg(metrics, "light", changed_date, digest, tz_label=tz_label),
    }
    for out, svg_content in rendered.items():
        write_atomic(out, svg_content)
        print(f"Wrote {out} (hash={digest[:12]}, metrics changed={changed_date})")

    status_report = {
        "status": "updated",
        "username": USERNAME,
        "timezone": tz_label,
        "last_successful_refresh_utc": refresh_utc_str,
        "last_successful_refresh_local": refresh_local_str,
        "last_metrics_change_date": changed_date,
        "window_utc": f"{from_iso} .. {to_iso}",
        "window_local": window_local,
        "previous_hash": prev_hash,
        "hash": digest,
        "metrics": metrics,
        "excluded": excluded,
    }
    write_status_outputs(status_report)
    print(f"Refresh OK ({refresh_utc_str} / {refresh_local_str} {tz_label}). Metrics updated.")
    print("Metrics:", json.dumps(metrics))
    print("Excluded:", json.dumps(excluded))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
