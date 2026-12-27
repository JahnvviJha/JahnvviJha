<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/banner-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/banner-light.svg" />
  <img alt="Jahnvvi Jha — Software Engineer · Backend, Full-Stack & Applied AI" src="./assets/banner-dark.svg" width="100%" />
</picture>

<br />

<p>
  <a href="https://www.linkedin.com/in/jahnvvijha/"><img src="https://img.shields.io/badge/LinkedIn-in%2Fjahnvvijha-4F46E5?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="mailto:jahnvijha24@gmail.com"><img src="https://img.shields.io/badge/Email-jahnvijha24%40gmail.com-6366F1?style=flat-square&logo=gmail&logoColor=white" alt="Email" /></a>
  <a href="https://leetcode.com/u/JahnvviJha/"><img src="https://img.shields.io/badge/LeetCode-JahnvviJha-312E81?style=flat-square&logo=leetcode&logoColor=white" alt="LeetCode" /></a>
  <a href="https://crewflow-five.vercel.app/"><img src="https://img.shields.io/badge/Flagship_Demo-CrewFlow-7C3AED?style=flat-square&logo=vercel&logoColor=white" alt="CrewFlow Live Demo" /></a>
</p>

</div>

---

### About

Final-year **Computer Science Engineering** undergraduate at **Chandigarh University (2023–2027)** and former **R&D Intern at DRDO–ADRDE**, targeting **SDE, Backend, Full-Stack, and Applied AI Engineering** roles at product companies, SaaS teams, and technology startups.

I focus on engineering systems that are secure, verifiable, and readable under the hood — from HTTP-only cookie authentication and atomic token rotation to modular REST APIs, automated testing, and real-time computer vision pipelines. My long-term direction is **scalable backend architecture, distributed systems, system design, cloud-native engineering, and applied AI (LLMs, RAG & AI agents)**.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/section-divider-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/section-divider-light.svg" />
  <img alt="" src="./assets/section-divider-dark.svg" width="100%" />
</picture>

### Experience & Education

| Period | Role & Organization | Verified Engineering Highlights |
| :--- | :--- | :--- |
| **Jun 2026 – Aug 2026** | **Research & Development Intern**<br/>**DRDO – ADRDE** · Agra, India | Built a real-time computer vision height-estimation pipeline in **Python & OpenCV** using **AprilTag 36h11**, camera intrinsic calibration, 6-DOF pose estimation (`solvePnP`), and ray-plane intersection. Designed a **multithreaded architecture** decoupling camera I/O, processing, and GUI rendering, with a **5-sample moving-average filter** and **10 Hz** automated data logging. |
| **Apr 2025 – May 2025** | **AI & Machine Learning Trainee**<br/>**Edunet Foundation** *(Microsoft & AICTE)* · Online | Completed hands-on foundational training in applied AI and machine learning covering data preprocessing, model development, and cloud AI concepts. |
| **2023 – 2027** | **B.E. Computer Science Engineering**<br/>**Chandigarh University** | Final-year undergraduate focusing on software engineering, backend architecture, core CS fundamentals, and applied AI. |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/section-divider-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/section-divider-light.svg" />
  <img alt="" src="./assets/section-divider-dark.svg" width="100%" />
</picture>

### Flagship Engineering Project

#### [`crewflow`](https://github.com/JahnvviJha/crewflow) — Employee & Task Management Platform

> Full-stack MERN platform for organizing employees, departments, and day-to-day task delivery with Kanban workflows, backend-enforced RBAC, and interactive API documentation.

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
- **Public Read-Only Demo Mode:** Visitors can click **Admin Demo** or **Employee Demo** with zero credentials — short-lived (`30m`) access-only JWT cookies with server-side `403` enforcement on mutations and hidden private admin records.
- **Reliability & Performance:** Single-flight Axios refresh interceptor preventing concurrent `401` races, per-task optimistic Kanban rollback, and route-level lazy code splitting (`−24.8%` raw / `−20.2%` gzip initial JS bundle in comparable local Vite builds).
- **Verification & Stack:** **63 automated backend tests** (`node:test` + Supertest, 11 suites on an isolated test DB) · **32 OpenAPI 3.0.3 operations** · React 19, Vite 7, Tailwind CSS v4, Redux Toolkit, TanStack Query v5, Node.js 22+, Express 5, MongoDB/Mongoose 9.

<p><sub><i>Note: Public demo runs on free tiers (Vercel Hobby, Render Free, MongoDB Atlas M0), so the first API call after inactivity may take 30–60s to wake. Conceptually inspired by Sheryians Cohort 3 TeamSync; implemented independently in a separate workspace.</i></sub></p>

<br />

### Selected Engineering Projects

<table>
  <tr>
    <td width="50%" valign="top">
      <h4><a href="https://github.com/JahnvviJha/Authentication_Product_CRUD_apis">Authentication_Product_CRUD_apis</a></h4>
      <p><strong>Full-Stack Auth &amp; REST API (AuthCapi)</strong></p>
      <p>E-commerce product CRUD API and React client implementing dual-token JWT authentication (<code>Bearer</code> access token + <code>httpOnly</code> refresh cookie with DB invalidation on logout), <code>bcrypt</code> hashing, <code>express-validator</code> rules, and modular MVC architecture.</p>
      <p><code>Node.js</code> · <code>Express 5</code> · <code>MongoDB</code> · <code>React 19</code> · <code>Tailwind v4</code></p>
      <p><a href="https://authentication-product-crud-apis.vercel.app"><strong>Live Demo ↗</strong></a> &nbsp;·&nbsp; <a href="https://github.com/JahnvviJha/Authentication_Product_CRUD_apis"><strong>Source ↗</strong></a></p>
    </td>
    <td width="50%" valign="top">
      <h4><a href="https://github.com/JahnvviJha/kanban-task-board">kanban-task-board</a></h4>
      <p><strong>Responsive Kanban Board &amp; Test Suite</strong></p>
      <p>3-column Kanban workflow with HTML5 drag-and-drop plus accessible keyboard/mobile quick-move controls, multi-parameter filtering, overdue detection, custom React hooks (<code>useTasks</code>, <code>useKanbanFilters</code>), LocalStorage sync, and <strong>23 automated logic tests</strong> + browser checks.</p>
      <p><code>React 19</code> · <code>Vite 8</code> · <code>Custom Hooks</code> · <code>Testing</code></p>
      <p><a href="https://kanban-task-board-ruddy.vercel.app"><strong>Live Demo ↗</strong></a> &nbsp;·&nbsp; <a href="https://github.com/JahnvviJha/kanban-task-board"><strong>Source ↗</strong></a></p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h4><a href="https://github.com/JahnvviJha/practice-tracker">practice-tracker</a></h4>
      <p><strong>Interview Preparation Tracker</strong></p>
      <p>Single-page tracker for DSA, Git workflows, and technical interview topics featuring real-time completion metrics, multi-criteria filtering, inline validation, quick status cycling, LocalStorage persistence, and <strong>18 unit tests + 19 headless browser assertions</strong>.</p>
      <p><code>React 19</code> · <code>Vite 8</code> · <code>LocalStorage</code> · <code>Puppeteer</code></p>
      <p><a href="https://practice-tracker-swart.vercel.app"><strong>Live Demo ↗</strong></a> &nbsp;·&nbsp; <a href="https://github.com/JahnvviJha/practice-tracker"><strong>Source ↗</strong></a></p>
    </td>
    <td width="50%" valign="top">
      <h4>More Verified Work</h4>
      <p>Additional focused builds across Python APIs and frontend fundamentals:</p>
      <ul>
        <li><a href="https://github.com/JahnvviJha/polynomial-api"><strong>polynomial-api</strong></a> — Python/Flask + NumPy REST API solving linear, quadratic &amp; degree-3+ polynomials with an interactive UI.</li>
        <li><a href="https://github.com/JahnvviJha/skyMart"><strong>skyMart</strong></a> — Responsive React + Tailwind storefront (<a href="https://sky-mart-self.vercel.app">Live ↗</a>).</li>
        <li><a href="https://github.com/JahnvviJha/sorting-visualizer"><strong>sorting-visualizer</strong></a> — Interactive JS sorting algorithm visualizer (<a href="https://sorting-visualizer-six-phi.vercel.app">Live ↗</a>).</li>
      </ul>
    </td>
  </tr>
</table>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/section-divider-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/section-divider-light.svg" />
  <img alt="" src="./assets/section-divider-dark.svg" width="100%" />
</picture>

### Technical Toolkit

> **Integrity note:** Technologies listed under **Demonstrated** appear in shipped repositories or my DRDO–ADRDE internship. Items under **Currently Learning** are active study areas — not yet claimed as production expertise.

#### Demonstrated
<table>
  <tr>
    <td width="24%"><strong>Languages</strong></td>
    <td>
      <img src="https://img.shields.io/badge/JavaScript-0F172A?style=flat-square&logo=javascript&logoColor=818CF8" alt="JavaScript" />
      <img src="https://img.shields.io/badge/Python-0F172A?style=flat-square&logo=python&logoColor=A78BFA" alt="Python" />
      <img src="https://img.shields.io/badge/Java-0F172A?style=flat-square&logo=openjdk&logoColor=C4B5FD" alt="Java" />
      <img src="https://img.shields.io/badge/TypeScript_(UI)-0F172A?style=flat-square&logo=typescript&logoColor=818CF8" alt="TypeScript" />
      <img src="https://img.shields.io/badge/HTML5-0F172A?style=flat-square&logo=html5&logoColor=94A3B8" alt="HTML5" />
      <img src="https://img.shields.io/badge/CSS3-0F172A?style=flat-square&logo=css3&logoColor=94A3B8" alt="CSS3" />
    </td>
  </tr>
  <tr>
    <td><strong>Backend &amp; APIs</strong></td>
    <td>
      <img src="https://img.shields.io/badge/Node.js-0F172A?style=flat-square&logo=nodedotjs&logoColor=818CF8" alt="Node.js" />
      <img src="https://img.shields.io/badge/Express.js_5-0F172A?style=flat-square&logo=express&logoColor=E2E8F0" alt="Express.js" />
      <img src="https://img.shields.io/badge/REST_APIs-0F172A?style=flat-square&logoColor=E2E8F0" alt="REST APIs" />
      <img src="https://img.shields.io/badge/JWT_%26_RBAC-0F172A?style=flat-square&logo=jsonwebtokens&logoColor=A78BFA" alt="JWT and RBAC" />
      <img src="https://img.shields.io/badge/OpenAPI_/_Swagger-0F172A?style=flat-square&logo=swagger&logoColor=818CF8" alt="OpenAPI / Swagger" />
      <img src="https://img.shields.io/badge/Flask-0F172A?style=flat-square&logo=flask&logoColor=E2E8F0" alt="Flask" />
    </td>
  </tr>
  <tr>
    <td><strong>Data &amp; Vision</strong></td>
    <td>
      <img src="https://img.shields.io/badge/MongoDB-0F172A?style=flat-square&logo=mongodb&logoColor=818CF8" alt="MongoDB" />
      <img src="https://img.shields.io/badge/Mongoose-0F172A?style=flat-square&logo=mongoose&logoColor=A78BFA" alt="Mongoose" />
      <img src="https://img.shields.io/badge/OpenCV-0F172A?style=flat-square&logo=opencv&logoColor=818CF8" alt="OpenCV" />
      <img src="https://img.shields.io/badge/NumPy-0F172A?style=flat-square&logo=numpy&logoColor=C4B5FD" alt="NumPy" />
      <img src="https://img.shields.io/badge/AprilTag_%2F_solvePnP-0F172A?style=flat-square" alt="AprilTag and solvePnP" />
    </td>
  </tr>
  <tr>
    <td><strong>Frontend</strong></td>
    <td>
      <img src="https://img.shields.io/badge/React_19-0F172A?style=flat-square&logo=react&logoColor=818CF8" alt="React 19" />
      <img src="https://img.shields.io/badge/Vite-0F172A?style=flat-square&logo=vite&logoColor=A78BFA" alt="Vite" />
      <img src="https://img.shields.io/badge/Tailwind_CSS_v4-0F172A?style=flat-square&logo=tailwindcss&logoColor=818CF8" alt="Tailwind CSS" />
      <img src="https://img.shields.io/badge/Redux_Toolkit-0F172A?style=flat-square&logo=redux&logoColor=A78BFA" alt="Redux Toolkit" />
      <img src="https://img.shields.io/badge/TanStack_Query-0F172A?style=flat-square&logo=reactquery&logoColor=C4B5FD" alt="TanStack Query" />
      <img src="https://img.shields.io/badge/React_Router-0F172A?style=flat-square&logo=reactrouter&logoColor=E2E8F0" alt="React Router" />
    </td>
  </tr>
  <tr>
    <td><strong>Testing &amp; Tooling</strong></td>
    <td>
      <img src="https://img.shields.io/badge/node%3Atest_%26_Supertest-0F172A?style=flat-square&logo=nodedotjs&logoColor=818CF8" alt="node:test and Supertest" />
      <img src="https://img.shields.io/badge/Puppeteer_Core-0F172A?style=flat-square&logo=puppeteer&logoColor=A78BFA" alt="Puppeteer Core" />
      <img src="https://img.shields.io/badge/Git_%26_GitHub-0F172A?style=flat-square&logo=git&logoColor=C4B5FD" alt="Git and GitHub" />
      <img src="https://img.shields.io/badge/Vercel_%26_Render-0F172A?style=flat-square&logo=vercel&logoColor=E2E8F0" alt="Vercel and Render" />
      <img src="https://img.shields.io/badge/Postman-0F172A?style=flat-square&logo=postman&logoColor=818CF8" alt="Postman" />
    </td>
  </tr>
</table>

#### Currently Learning &amp; Building Toward
<p>
  <img src="https://img.shields.io/badge/PostgreSQL_%26_SQL-1E1B4B?style=flat-square&logo=postgresql&logoColor=C4B5FD" alt="PostgreSQL and SQL" />
  <img src="https://img.shields.io/badge/Redis-1E1B4B?style=flat-square&logo=redis&logoColor=A5B4FC" alt="Redis" />
  <img src="https://img.shields.io/badge/TypeScript_(Backend)-1E1B4B?style=flat-square&logo=typescript&logoColor=C4B5FD" alt="TypeScript Backend" />
  <img src="https://img.shields.io/badge/Docker-1E1B4B?style=flat-square&logo=docker&logoColor=A5B4FC" alt="Docker" />
  <img src="https://img.shields.io/badge/System_Design-1E1B4B?style=flat-square" alt="System Design" />
  <img src="https://img.shields.io/badge/LLM_APIs_%26_RAG-1E1B4B?style=flat-square" alt="LLM APIs and RAG" />
  <img src="https://img.shields.io/badge/AI_Agents_%26_Evals-1E1B4B?style=flat-square" alt="AI Agents and Evals" />
  <img src="https://img.shields.io/badge/DSA_(Java)-1E1B4B?style=flat-square&logo=openjdk&logoColor=C4B5FD" alt="DSA in Java" />
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/section-divider-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/section-divider-light.svg" />
  <img alt="" src="./assets/section-divider-dark.svg" width="100%" />
</picture>

### Engineering Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/activity-card-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/activity-card-light.svg" />
  <img alt="Live GitHub engineering activity and language distribution" src="./assets/activity-card-dark.svg" width="100%" />
</picture>

<p><sub><i>Automatically regenerated daily via GitHub Actions directly from the GitHub GraphQL API — zero third-party card downtime.</i></sub></p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/section-divider-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/section-divider-light.svg" />
  <img alt="" src="./assets/section-divider-dark.svg" width="100%" />
</picture>

### Engineering Direction

- **Scalable Backend &amp; Distributed Systems:** Deepening relational modeling (PostgreSQL, ACID transactions, indexing), caching/rate limiting (Redis), observability, and clean API architecture.
- **Cloud-Native Fundamentals:** Containerization with Docker, CI/CD automation, reliable deployments, and production security hygiene.
- **Applied AI Engineering:** Moving beyond basic prompts toward structured outputs, retrieval-augmented generation (RAG), grounded citations, tool-calling agents, and measurable evaluations.
- **Core Problem Solving:** Consistent solo practice in Data Structures &amp; Algorithms (Java), OS, DBMS, and Computer Networks.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/section-divider-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/section-divider-light.svg" />
  <img alt="" src="./assets/section-divider-dark.svg" width="100%" />
</picture>

### Connect

Open to **SDE, Backend, Full-Stack, and Applied AI Engineering** internships and full-time roles (2027 graduate · open to relocate across India or remote).

<p>
  <a href="https://www.linkedin.com/in/jahnvvijha/"><img src="https://img.shields.io/badge/LinkedIn-Connect-4F46E5?style=flat-square&logo=linkedin&logoColor=white" alt="Connect on LinkedIn" /></a>
  <a href="mailto:jahnvijha24@gmail.com"><img src="https://img.shields.io/badge/Email-jahnvijha24%40gmail.com-6366F1?style=flat-square&logo=gmail&logoColor=white" alt="Send Email" /></a>
  <a href="https://leetcode.com/u/JahnvviJha/"><img src="https://img.shields.io/badge/LeetCode-Profile-312E81?style=flat-square&logo=leetcode&logoColor=white" alt="LeetCode Profile" /></a>
  <a href="https://github.com/JahnvviJha"><img src="https://img.shields.io/badge/GitHub-JahnvviJha-0F172A?style=flat-square&logo=github&logoColor=white" alt="GitHub Profile" /></a>
</p>

<br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/footer-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/footer-light.svg" />
  <img alt="Building reliable software, one system at a time." src="./assets/footer-dark.svg" width="100%" />
</picture>
