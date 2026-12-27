<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg" />
  <img alt="Jahnvvi Jha — Software Engineer · Backend, Full-Stack & Applied AI" src="./assets/banner-dark.svg" width="100%" />
</picture>

<p>
  <a href="https://www.linkedin.com/in/jahnvvijha/"><img src="https://img.shields.io/badge/LinkedIn-in%2Fjahnvvijha-4F46E5?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="mailto:jahnvijha24@gmail.com"><img src="https://img.shields.io/badge/Email-Contact-6366F1?style=flat-square&logo=gmail&logoColor=white" alt="Email" /></a>
  <a href="https://leetcode.com/u/JahnvviJha/"><img src="https://img.shields.io/badge/LeetCode-JahnvviJha-312E81?style=flat-square&logo=leetcode&logoColor=white" alt="LeetCode" /></a>
  <a href="https://crewflow-five.vercel.app/"><img src="https://img.shields.io/badge/Demo-CrewFlow-7C3AED?style=flat-square&logo=vercel&logoColor=white" alt="CrewFlow Live Demo" /></a>
</p>

</div>

---

### About

Final-year **Computer Science Engineering** undergraduate at **Chandigarh University (2023–2027)** and former **R&D Intern at DRDO–ADRDE**, targeting **SDE, Backend, Full-Stack, and Applied AI Engineering** roles at product companies, SaaS teams, and technology startups.

I focus on building secure, readable software — from HTTP-only cookie authentication and atomic token rotation to modular REST APIs, automated testing, and real-time computer vision pipelines. My long-term direction is **scalable backend architecture, distributed systems, system design, cloud-native engineering, and applied AI (LLMs, RAG & AI agents)**.

---

### Experience & Education

| Role & Period | Verified Highlights |
| :--- | :--- |
| **R&D Intern · DRDO – ADRDE**<br/><sub>Agra, India · Jun 2026 – Aug 2026</sub> | Built a real-time computer vision height-estimation pipeline in **Python & OpenCV** using **AprilTag 36h11**, camera intrinsic calibration, 6-DOF pose estimation (`solvePnP`), and ray-plane intersection. Designed a **multithreaded architecture** decoupling camera I/O, processing, and GUI rendering, with a **5-sample moving-average filter** and **10 Hz** automated data logging. |
| **AI & ML Trainee · Edunet Foundation**<br/><sub>Microsoft & AICTE · Apr 2025 – May 2025</sub> | Completed foundational training in applied AI and machine learning covering data preprocessing, model development, and cloud AI concepts. |
| **B.E. Computer Science Engineering**<br/><sub>Chandigarh University · 2023 – 2027</sub> | Final-year undergraduate focusing on software engineering, backend systems, core CS fundamentals, and applied AI. |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/section-divider-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/section-divider-light.svg" />
  <img alt="" src="./assets/section-divider-dark.svg" width="100%" />
</picture>

### Flagship Project — [`crewflow`](https://github.com/JahnvviJha/crewflow)

> Full-stack MERN employee and task management platform with Kanban workflows, backend-enforced RBAC, and interactive API documentation.

<p>
  <a href="https://crewflow-five.vercel.app/"><img src="https://img.shields.io/badge/Live_App-crewflow--five.vercel.app-4F46E5?style=flat-square&logo=vercel&logoColor=white" alt="Live App" /></a>
  <a href="https://crewflow-api.onrender.com/api/docs/"><img src="https://img.shields.io/badge/Swagger_UI-32_OpenAPI_Ops-6366F1?style=flat-square&logo=swagger&logoColor=white" alt="API Docs" /></a>
  <a href="https://github.com/JahnvviJha/crewflow"><img src="https://img.shields.io/badge/Tests-63_Passing_(node%3Atest)-312E81?style=flat-square&logo=nodedotjs&logoColor=white" alt="Backend Tests" /></a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/crewflow-arch-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/crewflow-arch-light.svg" />
  <img alt="CrewFlow Production Architecture" src="./assets/crewflow-arch-dark.svg" width="100%" />
</picture>

- **Security & Auth Lifecycle:** HTTP-only cookie JWTs, SHA-256 hashed **atomic refresh token rotation** (`findOneAndUpdate`), `tokenVersion` revocation on deactivation, backend-enforced RBAC, first-login password change gate, and Origin/CSRF validation.
- **Public Read-Only Demo Mode:** Visitors can explore **Admin Demo** or **Employee Demo** with no login credentials required — short-lived (`30m`) access-only JWT cookies with server-side `403` enforcement on mutations and hidden private admin records.
- **Reliability & Performance:** Single-flight Axios refresh interceptor coordinating concurrent `401` refreshes within a tab, per-task optimistic Kanban rollback, and route-level lazy code splitting (`−24.8%` raw / `−20.2%` gzip initial JS bundle in comparable local Vite builds).
- **Verification & Stack:** **63 automated backend tests** (`node:test` + Supertest, 11 suites on an isolated test DB) · **32 OpenAPI 3.0.3 operations** · React 19, Vite 7, Tailwind CSS v4, Redux Toolkit, TanStack Query v5, Node.js 22+, Express 5, MongoDB/Mongoose 9.

<sub><i>Note: Public demo runs on free tiers (Vercel Hobby, Render Free, MongoDB Atlas M0), so the first API request after inactivity may take ~30–60s to wake. Built in a separate workspace; conceptually inspired by Sheryians Cohort 3 TeamSync.</i></sub>

### Selected Projects

<table>
  <tr>
    <td width="50%" valign="top">
      <h4><a href="https://github.com/JahnvviJha/Authentication_Product_CRUD_apis">Authentication_Product_CRUD_apis</a></h4>
      <p><strong>Full-Stack Auth &amp; REST API (AuthCapi)</strong> — Product CRUD API and React client with dual-token JWT flow (<code>Bearer</code> access token + <code>httpOnly</code> refresh cookie with DB invalidation on logout), <code>bcrypt</code> hashing, <code>express-validator</code>, and modular MVC structure.</p>
      <p><code>Node.js</code> · <code>Express 5</code> · <code>MongoDB</code> · <code>React 19</code> · <code>Tailwind v4</code></p>
      <p><a href="https://authentication-product-crud-apis.vercel.app"><strong>Live Demo ↗</strong></a> &nbsp;·&nbsp; <a href="https://github.com/JahnvviJha/Authentication_Product_CRUD_apis"><strong>Source ↗</strong></a></p>
    </td>
    <td width="50%" valign="top">
      <h4><a href="https://github.com/JahnvviJha/kanban-task-board">kanban-task-board</a></h4>
      <p><strong>Responsive Kanban Board</strong> — 3-column workflow with HTML5 drag-and-drop plus keyboard/mobile quick-move controls, multi-parameter filtering, overdue alerts, custom hooks (<code>useTasks</code>, <code>useKanbanFilters</code>), LocalStorage sync, and <strong>23 logic tests</strong> + browser checks.</p>
      <p><code>React 19</code> · <code>Vite 8</code> · <code>Custom Hooks</code> · <code>Testing</code></p>
      <p><a href="https://kanban-task-board-ruddy.vercel.app"><strong>Live Demo ↗</strong></a> &nbsp;·&nbsp; <a href="https://github.com/JahnvviJha/kanban-task-board"><strong>Source ↗</strong></a></p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h4><a href="https://github.com/JahnvviJha/practice-tracker">practice-tracker</a></h4>
      <p><strong>Interview Prep Tracker</strong> — Single-page tracker for DSA, Git workflows, and technical topics with live completion metrics, multi-criteria filtering, inline validation, quick status cycling, LocalStorage persistence, and <strong>18 unit tests + 19 headless browser assertions</strong>.</p>
      <p><code>React 19</code> · <code>Vite 8</code> · <code>LocalStorage</code> · <code>Puppeteer</code></p>
      <p><a href="https://practice-tracker-swart.vercel.app"><strong>Live Demo ↗</strong></a> &nbsp;·&nbsp; <a href="https://github.com/JahnvviJha/practice-tracker"><strong>Source ↗</strong></a></p>
    </td>
    <td width="50%" valign="top">
      <h4>More Repositories</h4>
      <ul>
        <li><a href="https://github.com/JahnvviJha/polynomial-api"><strong>polynomial-api</strong></a> — Python/Flask + NumPy REST API for linear, quadratic &amp; degree-3+ polynomials with an interactive UI.</li>
        <li><a href="https://github.com/JahnvviJha/skyMart"><strong>skyMart</strong></a> — Responsive React + Tailwind storefront (<a href="https://sky-mart-self.vercel.app">Live ↗</a>).</li>
        <li><a href="https://github.com/JahnvviJha/sorting-visualizer"><strong>sorting-visualizer</strong></a> — Interactive JS sorting visualizer (<a href="https://sorting-visualizer-six-phi.vercel.app">Live ↗</a>).</li>
      </ul>
    </td>
  </tr>
</table>

---

### Technical Toolkit

<sub><b>Demonstrated</b> technologies appear in shipped repositories or my DRDO–ADRDE internship. <b>Currently Learning</b> reflects active study areas, not production claims.</sub>

| Area | Demonstrated |
| :--- | :--- |
| **Languages** | `JavaScript (ES6+)` · `Python` · `Java` · `HTML5` · `CSS3` |
| **Backend & APIs** | `Node.js` · `Express 5` · `REST APIs` · `JWT & RBAC` · `OpenAPI / Swagger` · `Flask` |
| **Data & Vision** | `MongoDB` · `Mongoose` · `OpenCV` · `NumPy` · `AprilTag / solvePnP` |
| **Frontend** | `React 19` · `Vite` · `Tailwind CSS v4` · `Redux Toolkit` · `TanStack Query` · `React Router` |
| **Testing & Tooling** | `node:test` · `Supertest` · `Puppeteer Core` · `Git & GitHub` · `Postman` · `Vercel` · `Render` |

**Currently Learning:** `PostgreSQL & SQL` · `Redis` · `TypeScript` · `Docker` · `System Design` · `LLM APIs & RAG` · `AI Agents & Evals` · `DSA (Java)`

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/section-divider-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/section-divider-light.svg" />
  <img alt="" src="./assets/section-divider-dark.svg" width="100%" />
</picture>

### Engineering Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/activity-card-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/activity-card-light.svg" />
  <img alt="GitHub project activity and language distribution" src="./assets/activity-card-dark.svg" width="100%" />
</picture>

<sub><i>Refreshed automatically via GitHub Actions from the GitHub GraphQL API when project metrics change. Forks, archived repositories, and the profile repository itself are excluded.</i></sub>

---

### Engineering Direction

- **Backend & Distributed Systems:** Relational modeling (PostgreSQL, ACID transactions, indexing), caching and rate limiting (Redis), observability, and clean API design.
- **Cloud-Native Fundamentals:** Docker containerization, CI/CD automation, reliable deployments, and security hygiene.
- **Applied AI Engineering:** Structured LLM outputs, retrieval-augmented generation (RAG), grounded citations, tool-calling agents, and practical evaluation.
- **Core CS:** Consistent solo practice in Data Structures & Algorithms (Java), OS, DBMS, and Computer Networks.

---

### Connect

Open to **SDE, Backend, Full-Stack, and Applied AI Engineering** internships and full-time roles (2027 graduate · open to relocate across India or remote).

<p>
  <a href="https://www.linkedin.com/in/jahnvvijha/"><img src="https://img.shields.io/badge/LinkedIn-Connect-4F46E5?style=flat-square&logo=linkedin&logoColor=white" alt="Connect on LinkedIn" /></a>
  <a href="mailto:jahnvijha24@gmail.com"><img src="https://img.shields.io/badge/Email-jahnvijha24%40gmail.com-6366F1?style=flat-square&logo=gmail&logoColor=white" alt="Send Email" /></a>
  <a href="https://leetcode.com/u/JahnvviJha/"><img src="https://img.shields.io/badge/LeetCode-Profile-312E81?style=flat-square&logo=leetcode&logoColor=white" alt="LeetCode Profile" /></a>
  <a href="https://github.com/JahnvviJha"><img src="https://img.shields.io/badge/GitHub-JahnvviJha-0F172A?style=flat-square&logo=github&logoColor=white" alt="GitHub Profile" /></a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/footer-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/footer-light.svg" />
  <img alt="Building reliable software, one system at a time." src="./assets/footer-dark.svg" width="100%" />
</picture>
