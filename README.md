<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg" />
  <img alt="Jahnvvi Jha — Software Engineer · Backend, Systems & Cloud-Native" src="./assets/banner-dark.svg" width="100%" />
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

Final-year **Computer Science Engineering** undergraduate and former **R&D Intern at DRDO–ADRDE**, targeting **SDE, Backend, Full-Stack, and Applied AI** roles at product companies, SaaS teams, and startups.

My primary direction is **backend engineering, distributed systems, system design, and cloud-native software**, complemented by full-stack development and modern AI engineering — building secure APIs, reliable software, and well-tested applications.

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

*Demo note: Hosted on free tiers (Vercel Hobby, Render Free, MongoDB Atlas M0), so the first API request after inactivity may take ~30–60s to wake. Built in a separate workspace; conceptually inspired by Sheryians Cohort 3 TeamSync.*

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
      <p><strong>Interview Prep Tracker</strong> — Single-page tracker for DSA, Git workflows, and technical topics with live completion metrics, multi-criteria filtering, inline validation, quick status cycling, LocalStorage persistence, and <strong>18 logic checks + 19 headless browser assertions</strong>.</p>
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

### Experience & Education

| Role & Period | Verified Highlights |
| :--- | :--- |
| **R&D Intern · DRDO – ADRDE**<br/>Agra, India · Jun 2026 – Aug 2026 | Built a real-time height-estimation pipeline in **Python & OpenCV** for a specific research task using **AprilTag 36h11**, camera intrinsic calibration, 6-DOF pose estimation (`solvePnP`), and ray-plane intersection. Designed a **multithreaded architecture** decoupling camera I/O, processing, and GUI rendering, with a **5-sample moving-average filter** and **10 Hz** automated data logging. |
| **AI & ML Trainee · Edunet Foundation**<br/>Microsoft & AICTE · Apr 2025 – May 2025 | Completed foundational training in applied AI and machine learning covering data preprocessing, model development, and cloud AI concepts. |
| **B.E. Computer Science Engineering**<br/>Chandigarh University · 2023 – 2027 | Final-year undergraduate focusing on software engineering, backend systems, core CS fundamentals, and applied AI. |

---

### Technical Toolkit

**Demonstrated** — technologies used in shipped repositories or prior internship work.

| Area | Technologies |
| :--- | :--- |
| **Languages & Web Fundamentals** | `JavaScript (ES6+)` · `Python` · `Java` · `HTML5` · `CSS3` |
| **Backend & APIs** | `Node.js` · `Express 5` · `REST APIs` · `JWT & RBAC` · `OpenAPI / Swagger` · `Flask` |
| **Data & Prior Internship Tools** | `MongoDB` · `Mongoose` · `NumPy` · `OpenCV` · `AprilTag / solvePnP` |
| **Frontend** | `React 19` · `Vite` · `Tailwind CSS v4` · `Redux Toolkit` · `TanStack Query` · `React Router` |
| **Testing & Tooling** | `node:test` · `Supertest` · `Puppeteer Core` · `Git & GitHub` · `Postman` · `Vercel` · `Render` |

---

### Learning & Engineering Direction

*Active study and planned learning — separate from the demonstrated skills above, not yet claimed as production experience.*

- **Backend, Distributed Systems & Cloud-Native:** `PostgreSQL & SQL` (relational modeling, ACID transactions, indexing), `Redis` (caching & rate limiting), backend `TypeScript`, `Docker`, CI/CD automation, system design, and core CS / solo `DSA (Java)`.
- **Applied AI & LLM Engineering:** Modern AI-powered software development via DataCamp's *Associate AI Engineer for Developers* track *(planned / early progress)* and self-study — covering `OpenAI API`, prompt engineering, `Hugging Face`, `embeddings` & vector databases (`Pinecone`), `RAG`, tool calling, `AI agents`, `LangChain`, `LangGraph`, `MCP`, AI evaluation, and deployment (`LLMOps`).

---

<details>
<summary><strong>GitHub Activity Snapshot</strong> — auto-updated project metrics &amp; language distribution</summary>

<br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/activity-card-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/activity-card-light.svg" />
  <img alt="GitHub project activity and language distribution" src="./assets/activity-card-dark.svg" width="100%" />
</picture>

*Refreshed automatically via GitHub Actions from the GitHub GraphQL API when project metrics change. Forks, archived repositories, and the profile repository itself are excluded.*

</details>

---

### Connect

Open to **SDE, Backend, Full-Stack, and Applied AI** internships and full-time roles (2027 graduate · open to relocate across India or remote).

<p>
  <a href="https://www.linkedin.com/in/jahnvvijha/"><img src="https://img.shields.io/badge/LinkedIn-Connect-4F46E5?style=flat-square&logo=linkedin&logoColor=white" alt="Connect on LinkedIn" /></a>
  <a href="mailto:jahnvijha24@gmail.com"><img src="https://img.shields.io/badge/Email-jahnvijha24%40gmail.com-6366F1?style=flat-square&logo=gmail&logoColor=white" alt="Send Email" /></a>
  <a href="https://leetcode.com/u/JahnvviJha/"><img src="https://img.shields.io/badge/LeetCode-Profile-312E81?style=flat-square&logo=leetcode&logoColor=white" alt="LeetCode Profile" /></a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/footer-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/footer-light.svg" />
  <img alt="Building reliable software, one system at a time." src="./assets/footer-dark.svg" width="100%" />
</picture>
