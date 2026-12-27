#!/usr/bin/env python3
"""Generate dark & light GitHub engineering snapshot SVGs from the live GitHub API.

Uses only the Python standard library so CI stays fast and dependency-free.
"""

from __future__ import annotations

import datetime as dt
import html
import json
import os
import pathlib
import sys
import urllib.request

USERNAME = os.environ.get("GH_USERNAME", "JahnvviJha")
ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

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

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      totalRepositoryContributions
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
          }
        }
      }
    }
    repositories(first: 100, privacy: PUBLIC, isFork: false) {
      totalCount
      nodes {
        name
        isArchived
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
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


def fetch_github_data(token: str) -> dict:
    payload = json.dumps({"query": QUERY, "variables": {"login": USERNAME}}).encode("utf-8")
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
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if "errors" in data:
        raise RuntimeError(f"GraphQL errors: {data['errors']}")
    return data["data"]["user"]


def compute_metrics(user: dict) -> dict:
    cc = user["contributionsCollection"]
    cal = cc["contributionCalendar"]
    repos = user["repositories"]
    lang_bytes: dict[str, int] = {}

    for node in repos["nodes"]:
        if node.get("isArchived"):
            continue
        # Exclude the profile README repository from code language stats
        if node["name"].lower() == USERNAME.lower():
            continue
        for edge in node["languages"]["edges"]:
            name = edge["node"]["name"]
            lang_bytes[name] = lang_bytes.get(name, 0) + int(edge["size"])

    total_bytes = sum(lang_bytes.values()) or 1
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

    # Last 20 weeks aggregated by week for a crisp spark-bar strip
    weeks = cal["weeks"][-20:]
    weekly_totals = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in weeks]
    active_days = sum(
        1 for w in cal["weeks"] for d in w["contributionDays"] if d["contributionCount"] > 0
    )

    return {
        "total_contributions": int(cal["totalContributions"]),
        "commits": int(cc["totalCommitContributions"]),
        "repos_created": int(cc["totalRepositoryContributions"]),
        "prs": int(cc["totalPullRequestContributions"]),
        "public_repos": int(repos["totalCount"]),
        "active_days": int(active_days),
        "weekly_totals": weekly_totals,
        "top_langs": top_langs,
        "updated_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d"),
    }


def render_svg(metrics: dict, theme: str) -> str:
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

    # Metric tiles (left half)
    tiles = [
        ("CONTRIBUTIONS", str(metrics["total_contributions"]), "past 12 months"),
        ("COMMITS", str(metrics["commits"]), "default branches"),
        ("PUBLIC REPOS", str(metrics["public_repos"]), f"{metrics['repos_created']} created (1y)"),
        ("ACTIVE DAYS", str(metrics["active_days"]), "coding days (1y)"),
    ]
    tile_svgs = []
    for idx, (label, val, sub) in enumerate(tiles):
        x = 34 + idx * 140
        tile_svgs.append(
            f'<g transform="translate({x}, 54)">'
            f'<rect width="128" height="84" rx="10" fill="{card_bg}" stroke="{card_border}" stroke-width="1"/>'
            f'<text x="14" y="24" fill="{subtle}" font-size="9.5" font-weight="600" letter-spacing="0.9" class="mono">{html.escape(label)}</text>'
            f'<text x="14" y="56" fill="{value_col}" font-size="28" font-weight="700" class="sans">{html.escape(val)}</text>'
            f'<text x="14" y="73" fill="{muted}" font-size="10" class="sans">{html.escape(sub)}</text>'
            f'</g>'
        )

    # 20-week activity spark-bars (bottom-left)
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

    # Language distribution stacked bar + legend (right half)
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
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 264" width="1200" height="264" role="img" aria-label="GitHub engineering activity and language distribution for {html.escape(USERNAME)}">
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
  <text x="34" y="34" fill="{eyebrow}" font-size="11" font-weight="600" letter-spacing="1.6" class="mono">GITHUB SNAPSHOT · LIVE METRICS</text>
  <text x="1166" y="34" text-anchor="end" fill="{subtle}" font-size="10.5" class="mono">@{html.escape(USERNAME)} · updated {metrics['updated_utc']}</text>

  <!-- Stat tiles -->
  {''.join(tile_svgs)}

  <!-- 20-week activity spark chart -->
  <rect x="34" y="152" width="548" height="90" rx="10" fill="{card_bg}" stroke="{card_border}" stroke-width="1"/>
  <text x="48" y="170" fill="{subtle}" font-size="9.5" font-weight="600" letter-spacing="0.9" class="mono">20-WEEK CONTRIBUTION CADENCE</text>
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
  <text x="{lang_x}" y="228" fill="{subtle}" font-size="10" class="mono">Computed directly via GitHub GraphQL API · excludes forks &amp; profile repo</text>
</svg>
"""


def main() -> int:
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if not token:
        print("ERROR: GITHUB_TOKEN environment variable is required.", file=sys.stderr)
        return 1

    user = fetch_github_data(token)
    metrics = compute_metrics(user)
    ASSETS.mkdir(parents=True, exist_ok=True)

    for theme in ("dark", "light"):
        out = ASSETS / f"activity-card-{theme}.svg"
        out.write_text(render_svg(metrics, theme), encoding="utf-8")
        print(f"Wrote {out}")

    print("Metrics:", json.dumps(metrics))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
