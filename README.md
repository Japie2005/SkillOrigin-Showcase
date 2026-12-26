# SkillOrigin

**Proof over pedigree.** An evidence-led recruitment platform designed to help employers evaluate applications against job requirements, while helping candidates discover opportunities and track their progress.

Developed by [Japie Aphane](https://github.com/Japie2005), independent software developer based in South Africa.

## Interactive showcase

[Open the interactive demo](https://japie2005.github.io/SkillOrigin-Showcase/) (available after GitHub Pages is enabled).

Explore three workspaces:

- **Employer:** switch vacancies, filter applicants, view evidence charts by requirement priority, expand source excerpts and change hiring stages.
- **Candidate:** search jobs, save opportunities and submit a sample application. Return to the employer workspace to see the same application; stage changes also appear in the candidate workspace.
- **Administration:** review synthetic organisation and recruitment data.

Try the light/dark theme, mobile layout and Reset demo control.

The demo uses entirely fictional records stored in memory. It does not authenticate users, accept real CVs, execute AI assessments, process payments, send email or connect to a backend. Refresh or reset to restore the initial dataset. No personal data is required.

To run locally, from the repository root:

```bash
python3 -m http.server 8080 --directory docs
```

Open http://localhost:8080. No npm install or service credentials are required.

## Screenshots from the actual application

Screenshots below were captured from the private application in an isolated browser acceptance environment, using synthetic accounts, documents and vacancies. The evidence graph shows a controlled test fixture and is not an assessment of a real person.

### Welcome
![SkillOrigin welcome screen](docs/assets/01-welcome.png)

### Vacancy discovery
![Job discovery with search and filters](docs/assets/03-public-discovery.png)

### Employer workspace and requirement evidence
![Employer applicant evidence chart](docs/assets/08-evidence-chart.png)

The graph shows counts of demonstrated, partial, not-demonstrated and human-review evidence. Required and preferred criteria are separated; source excerpts retain page references. The system does not treat evidence absence as lack of ability or produce a hiring decision.

### Responsive mobile view
<img src="docs/assets/09-evidence-mobile.png" alt="Mobile assessment chart in dark mode" width="320">

## Implementation highlights

The full SkillOrigin v0.1.1 application is maintained in a **separate private repository**. This public repository contains only a standalone, interactive demonstration, screenshots and engineering documentation.

| Area | Implemented in private application |
| --- | --- |
| Candidate portal | Public vacancy discovery, application tracking, saved jobs, CV upload, interview responses |
| Employer portal | Vacancy management, criteria, applicant pipeline, evidence-based CV assessment, interviews, notes and history |
| Administration | Employer approval and organisation management |
| Assessment | Structured evidence categories, source/page provenance, asynchronous queue, usage entitlements |
| Authentication and access | Role-based permissions, tenant isolation, email verification, reset and invitation links |
| Documents | Application-bound CVs, controlled access, file scanning boundaries |
| Billing | Admin-managed plans, Paystack hosted checkout, order verification and idempotent renewal handling |
| Infrastructure | Docker-based services, Caddy reverse proxy, migration and deployment scripts, backup and restore rehearsal tooling |
| UX | Responsive design, light/dark mode, accessible controls and charts, no third-party stock images |

## Architecture

```mermaid
flowchart TD
  WEB["React / TypeScript / Vite"]
  API["Node.js / Express / Prisma"]
  PG[("PostgreSQL")]
  REDIS[("Redis / BullMQ")]
  WORKER["Assessment worker"]
  AI["Python assessment service"]
  DOC["Protected document storage / scanner"]
  SMTP["SMTP"]
  PAY["Paystack hosted checkout"]
  WEB --> API
  API --> PG
  API --> REDIS
  REDIS --> WORKER
  WORKER --> AI
  WORKER --> DOC
  WORKER --> PG
  API --> DOC
  API --> SMTP
  API --> PAY
```

Production infrastructure includes Docker Compose and Caddy. Separate roles and deployment controls protect data and operational boundaries.

## Release verification

Private application release: **v0.1.1 — 26 December 2026**.

| Verification | Result reported from release tests |
| --- | --- |
| ESLint | Passed |
| TypeScript checks | Passed |
| Production build | Passed |
| Standard backend tests | 29 passed; 7 integration tests intentionally skipped |
| Isolated backend suite | 36 passed across 14 test files, including 7 integration tests |
| Fresh database migration | 10 applied successfully |
| Browser acceptance | Passed |
| npm audit | 0 vulnerabilities reported at the time |

The browser acceptance suite exercised SMTP email verification through a disposable test mail service, evidence chart rendering, employer approval and publication, public search, CV upload, save/apply, stage transitions, interview response, admin search, mobile dark mode and session expiry. This does not demonstrate delivery to a real email inbox, live provider payment processing, production AI performance or complete security assurance.

The isolated integration tests cover account links, tenant isolation, payment workflow, assessment queues and entitlements, recruitment operations, role boundaries and vacancy discovery. Test results refer to the release snapshot, not to the public static demonstration.

## Demonstration scope and production boundaries

The public demo is intentionally separate from the application. No private source code, databases, actual CVs, credentials, or third-party photographs are included. It is not a production recruitment service.

The private application provides a production infrastructure foundation. Before opening it to actual customers, configure and verify live service endpoints and credentials, SMTP deliverability, malware scanning, billing, AI provider behavior if enabled, operational recovery, security and privacy obligations, and human-led assessment practices.

## Public showcase implementation

This repository is a dependency-free static site inside `docs/`. It is suitable for GitHub Pages using the `main` branch and the `/docs` folder. All demo interactions are local browser simulations.

**Developer:** Japie Aphane — [GitHub](https://github.com/Japie2005).

### Optional showcase browser test

With the local HTTP server running:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install playwright
.venv/bin/python -m playwright install chromium
.venv/bin/python tests/browser_check.py
```
