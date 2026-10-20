# MEMORY.md

# Personal Care Intelligence Platform — Project Memory & Change Log

**Version:** 1.1  
**Purpose:** Persistent project memory for the AI development process and the human team.

---

## 1. What Is This File?

`MEMORY.md` is the project's long-term memory.

While `TASK.md` answers:

> **What needs to be built?**

`MEMORY.md` answers:

> **What has happened, what decisions were made, what changed, what is currently working, and what should the AI remember before making the next change?**

The AI should read this file before making substantial changes to the project.

This file should be updated whenever an important project decision, implementation change, bug, discovery, blocker, architectural change, or development milestone occurs.

---

# 2. Memory Rules

### Rule 1 — Never erase important history

Do not delete old decisions simply because the implementation changed.

Instead, record the new decision and explain what changed.

### Rule 2 — Keep current state obvious

The latest project status should be easy to find.

Use the **Current Project State** section for the latest truth.

### Rule 3 — Record WHY, not just WHAT

Bad:

```text
Changed recommendation.py
```

Better:

```text
Changed recommendation.py because budget filtering was previously applied after ranking,
which could produce recommendations outside the user's budget.
```

### Rule 4 — Distinguish facts from assumptions

Use:

```text
Confirmed:
```

for verified project behavior.

Use:

```text
Assumption:
```

for something not yet verified.

Use:

```text
Decision:
```

for an intentional team choice.

### Rule 5 — Never invent project history

If the AI does not know why something was implemented, it should say:

```text
Reason: Unknown / needs team confirmation.
```

instead of inventing a reason.

### Rule 6 — Keep this file concise

Do not paste entire source files into `MEMORY.md`.

Record decisions, changes, discoveries, bugs, important implementation details and context.

---

# 3. Current Project State

> **This section is the most important section for the AI to read first.**

## Project Status

```text
Overall Project Progress: Not recalculated

Current Phase:
Foundation and backend MVP groundwork

Current Development State:
Confirmed by the project owner in the local development environment: Flask application factory, MySQL/SQLAlchemy models and migrations, authentication service/routes, and recommendation-service foundation are implemented. The owner reports 36 passing tests after authentication work. Authentication changes were local/uncommitted at the latest checkpoint and are not confirmed on GitHub main.

Current Focus:
Prepare a minimal HTML/CSS/JavaScript frontend using the existing Flask structure and connect it to a verified assessment-to-recommendation API flow.

Last Major Milestone:
Product recommendation foundation merged into main at commit 5808590 (2026-10-13). Subsequent local work added authentication routes/service and CSRF protection; see the latest session entry.

Next Major Milestone:
Inspect actual routes and frontend structure, identify missing assessment/recommendation HTTP endpoints, then deliver a minimal working review demo by 2026-10-22.
```

## Current Architecture

```text
Frontend
   ↓
Flask Routes
   ↓
Services
   ↓
AI / ML Intelligence
   ↓
Recommendation / Journey Layer
   ↓
MySQL / Data Layer

Supporting systems:
- Knowledge Base
- Background Jobs
- Notifications
- External Data/Services
```

## Current Technology Stack

```text
Backend:
Python
Flask

Frontend:
HTML
CSS
JavaScript
Bootstrap

Database:
MySQL

Machine Learning:
Scikit-learn
CNN / Deep Learning framework
Pandas
NumPy

AI / Recommendation:
Random Forest
Cosine Similarity
Rule / Constraint Engine

Background:
APScheduler

Email:
Flask-Mail / SMTP

Version Control:
Git
GitHub
```

---

# 4. Current Project Structure

The expected project structure is:

```text
personal-care-intelligence-platform/
│
├── app.py
├── config.py
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
├── README.md
│
├── routes/
├── services/
├── models/
├── ml/
├── trained_models/
├── knowledge/
├── data/
├── jobs/
├── database/
├── templates/
├── static/
├── uploads/
├── tests/
└── docs/
    ├── PRD.md
    ├── ARCHITECTURE.md
    ├── DESIGN.md
    ├── RULES.md
    ├── TASK.md
    └── MEMORY.md
```

> This is the planned structure. Update this section when the actual structure changes.

---

# 5. Important Project Decisions

Record decisions that should influence future implementation.

| Date | Decision | Reason | Status |
|---|---|---|---|
| 2026-09-24 | Use a modular Flask monolith for the MVP | Keeps the project manageable while maintaining separation of concerns | Active |
| 2026-09-24 | Use MySQL as the primary database | Matches the project architecture and college/project requirements | Active |
| 2026-09-24 | Keep ML training separate from inference | Prevents training logic from being mixed into application runtime | Active |
| 2026-09-24 | Store trained model artifacts separately from ML code | Keeps source code and generated model files organized | Active |
| 2026-09-24 | Use deterministic rules for safety, budget and compatibility constraints | AI output must not bypass hard constraints | Active |
| 2026-09-24 | Use Cosine Similarity for product/profile matching | Supports explainable feature-based product matching | Active |
| 2026-09-24 | Use Random Forest for structured prediction/classification | Fits structured user/profile features | Active |
| 2026-09-24 | Use CNN for supported image-analysis tasks | Provides the planned visual intelligence component | Active |
| 2026-09-24 | Budget 0 must not trigger fabricated products or arbitrary DIY remedies | Recommendations must remain realistic and safe | Active |
| 2026-09-24 | Chatbot must orchestrate real platform capabilities | Avoids building a generic chatbot disconnected from the application | Active |
| 2026-09-24 | Use curated knowledge for safety, ingredients and home-care guidance | Prevents unsupported generated guidance | Active |
| 2026-09-24 | `.env` must never be committed to GitHub | Protects credentials and secrets | Active |
| 2026-09-24 | `.env.example` should be committed as the configuration template | Allows teammates to reproduce the required environment variables | Active |
| 2026-09-24 | Team development should use feature branches and Pull Requests | Prevents uncontrolled direct changes to `main` | Active |

---

# 6. Current Development Decisions

Use this section for decisions made during active implementation.

### Decision Template

```text
Date:
Decision:
Affected area:
Why:
Alternatives considered:
Chosen approach:
Impact:
Status:
```

### Current Entries

```text
- Review deadline: 2026-10-22.
- Review MVP: responsive HTML/CSS/JavaScript interface and working assessment-to-recommendation demo. Image/CNN analysis is deferred to the next review.
- Use feature branches and review before merging. Do not overwrite or clean uncommitted work.
```

---

# 7. Changes Log

Record meaningful changes to the project.

| Date | Change | Files/Area | Reason | Impact |
|---|---|---|---|---|
| 2026-09-24 | Created initial Git repository | Git/GitHub | Start team collaboration | Project now version-controlled |
| 2026-09-24 | Added initial documentation set | `docs/` | Establish project source of truth | AI/team now have project specifications |
| 2026-09-24 | Added `TASK.md` | `docs/TASK.md` | Break project into verifiable tasks | Development can be tracked |
| 2026-09-24 | Added `MEMORY.md` | `docs/MEMORY.md` | Preserve decisions and project context | AI can maintain continuity |
| 2026-10-11 | Added initial Flask endpoint tests | `tests/test_app.py` | Verify basic application routes and HTTP responses | All 3 tests passed |
| 2026-10-11 | Added MySQL/SQLAlchemy models and migrations for user/profile, assessment/concern, product, attribute, ingredient and product-ingredient data | `models/`, migrations and tests | Establish persistent data foundation | Latest known migration revision `183e9dd09763`; test DB migration setup verified |
| 2026-10-13 | Added product recommendation foundation | `services/recommendation_service.py`, tests | Match verified concern attributes and enforce active/availability and budget/currency constraints | PR #6 merged as `5808590`; recommendation tests reported passing |
| 2026-10-20 | Added local authentication/security foundation | `services/auth_service.py`, `routes/auth_routes.py`, `app.py`, `config.py`, tests | Registration/login/logout/current-user endpoints, password hashing, sessions and CSRF protection | Owner reports 36 tests passing; local changes were uncommitted and are not confirmed on GitHub main |
---

# 8. Important Discoveries

Record things discovered during implementation that future AI sessions should know.

### Discovery Template

```text
Date:
Discovery:
How it was discovered:
Affected area:
Required action:
Status:
```

### Current Discoveries

```text
- Test database personal_care_test_db is separate from the development database; test setup applies migrations.
- Assessment creation and a public recommendation HTTP endpoint have not been confirmed. Verify routes before frontend integration.
- Latest local app state enables Flask-WTF CSRF protection; frontend POST requests must handle CSRF rather than disabling protection.
- Owner reports 36 passing tests after local authentication work. Re-run tests after integration; do not assume local uncommitted changes are on GitHub main.
```

---

# 9. Known Bugs

Record known bugs even if they are not currently being fixed.

| ID | Date | Bug | Severity | Area | Status | Notes |
|---|---|---|---|---|---|---|
| BUG-001 | — | No known implementation bug recorded yet | — | — | — | — |

### Bug Template

```text
Bug ID:
Date:
Description:
Steps to reproduce:
Expected behavior:
Actual behavior:
Affected files:
Severity:
Workaround:
Status:
Fix:
```

---

# 10. Known Limitations

Record limitations that are intentional or currently unavoidable.

| Date | Limitation | Reason | Planned Solution | Status |
|---|---|---|---|---|
| 2026-09-24 | Environmental intelligence starts with state-level water hardness | MVP scope | Expand to city/TDS/climate/humidity/pollution/UV later | Planned |
| 2026-09-24 | Deal data may initially be manually curated | Avoid unstable scraping dependency | Add legitimate APIs/affiliate integrations later | Planned |
| 2026-09-24 | Image analysis supports only defined categories | Model capability must remain bounded | Expand supported categories after validation | Planned |

---

# 11. Technical Debt

Record shortcuts or temporary implementations that should eventually be improved.

| ID | Date | Technical Debt | Reason | Priority | Planned Action | Status |
|---|---|---|---|---|---|---|
| TD-001 | — | No technical debt recorded yet | — | — | — | — |

### Technical Debt Template

```text
ID:
Date:
Description:
Why it exists:
Risk:
Priority:
Planned solution:
Status:
```

---

# 12. Blockers

Record anything preventing progress.

| ID | Date | Blocker | Affected Task | Owner | Status | Resolution |
|---|---|---|---|---|---|---|
| BLOCK-001 | — | No active blocker recorded | — | — | — | — |

### Blocker Template

```text
Blocker ID:
Date:
Description:
Affected task:
Owner:
What is needed:
Status:
Resolution:
```

---

# 13. AI Context

This section contains information the AI should keep in mind while coding.

## Product Identity

The product is a:

> **Personal Care Intelligence Platform**

It is not simply:

- a chatbot
- an e-commerce site
- a product catalog
- a medical diagnosis tool
- a generic recommendation engine

Its intended journey is:

```text
Understand / Assess
        ↓
Analyze
        ↓
Recommend
        ↓
Plan / Routine
        ↓
Follow
        ↓
Track
        ↓
Improve
        ↓
Reassess
```

## Major Domains

```text
Skin Care
Hair Care
Scalp Care
Body Care
Oral Care
Fragrance
Lifestyle Context
Environment
Products / Ingredients
Routines
Progress
Deals
```

## Core Intelligence

```text
Structured User Data
        +
Assessment
        +
Optional Image Analysis
        +
Environment
        +
Product / Ingredient Data
        ↓
AI / ML + Rules
        ↓
Recommendations
        ↓
Routine / Roadmap
        ↓
Progress
        ↓
Reassessment
```

---

# 14. AI Development Rules

Before making a substantial change, the AI should:

```text
1. Read RULES.md
2. Read the relevant part of PRD.md
3. Read the relevant part of ARCHITECTURE.md
4. Read DESIGN.md when UI is affected
5. Read TASK.md
6. Read MEMORY.md
7. Inspect the existing implementation
8. Identify dependencies
9. Make the smallest appropriate change
10. Validate the change
11. Update TASK.md
12. Update MEMORY.md if the change affects project memory
```

### Important

The AI should **not**:

```text
❌ Rewrite working code unnecessarily
❌ Assume missing functionality exists
❌ Invent project requirements
❌ Invent product data
❌ Invent APIs
❌ Bypass safety rules
❌ Mark untested code as complete
❌ Delete historical project decisions
❌ Change architecture silently
```

---

# 15. Architecture Change Log

Any architectural change should be recorded here.

### Architecture Change Template

```text
Date:
Change:
Previous architecture:
New architecture:
Reason:
Affected modules:
Migration required:
Approved by:
Status:
```

### Current Architecture Changes

```text
- Flask application factory initializes SQLAlchemy and Flask-Migrate.
- Latest local state registers authentication endpoints under /api/auth and initializes CSRF protection.
- Use the existing Flask templates/static conventions for the review frontend; do not introduce a separate frontend framework.
```

---

# 16. Database Change Log

Record schema changes here.

### Database Change Template

```text
Date:
Migration:
Tables affected:
Change:
Reason:
Backward compatible:
Migration tested:
Status:
```

### Current Database Changes

```text
- User/profile, assessment/assessment-concern, product/product-attribute, ingredient and product-ingredient mapping tables have migrations.
- Latest known migration revision: 183e9dd09763.
- Test database migrations and expected tables were verified.
```

---

# 17. ML Model Memory

Record model decisions, datasets, versions and evaluation information here.

## CNN

```text
Model:
Status:
Supported categories:
Dataset:
Preprocessing:
Version:
Validation metrics:
Known limitations:
```

## Random Forest

```text
Model:
Status:
Features:
Dataset:
Target:
Version:
Validation metrics:
Known limitations:
```

## Recommendation System

```text
Similarity:
Cosine Similarity

Other scoring:
To be recorded during implementation.

Constraints:
Budget
Compatibility
Environment
Safety
Availability
User profile
```

### ML Change Template

```text
Date:
Model:
Version:
Change:
Reason:
Dataset change:
Metrics:
Impact:
Status:
```

---

# 18. Data / Knowledge Base Memory

Record important dataset and knowledge-base decisions.

### Product Data

```text
Source:
Status:
Fields:
Validation:
Last updated:
Known limitations:
```

### Ingredient Knowledge

```text
Source:
Status:
Coverage:
Validation:
Last updated:
Known limitations:
```

### Environmental Data

```text
Initial scope:
State-level water hardness

Future scope:
City
TDS
Water hardness
Climate
Humidity
Pollution
UV
Season
```

### Safety Knowledge

```text
Source:
Status:
Coverage:
Validation:
Last updated:
```

---

# 19. API / Integration Memory

Record external services and important API decisions.

| Service | Purpose | Environment | Status | Notes |
|---|---|---|---|---|
| MySQL | Database | Local/Production | Planned | Primary database |
| SMTP / Flask-Mail | Email | Local/Production | Planned | Deal/reminder notifications |
| APScheduler | Background jobs | Application | Planned | Scheduled tasks |
| External marketplace APIs | Deal/product data | Future | Planned | Prefer legitimate APIs |

Never store API keys, passwords or secrets in this file.

---

# 20. Team Memory

Record team-level implementation information.

| Member | Responsibility | Current Work | Branch | Notes |
|---|---|---|---|---|
| Member 1 | — | — | — | — |
| Member 2 | — | — | — | — |
| Member 3 | — | — | — | — |
| Member 4 | — | — | — | — |

Update this when responsibilities change.

---

# 21. Current Sprint

Use this section for the work currently being performed.

```text
Sprint:
Start date:
Target end date:

Primary goal:

Tasks in progress:
- None

Completed this sprint:
- None

Blocked:
- None

Next:
- Validate project foundation
```

---

# 22. Session / AI Work Log

This is especially useful when AI is doing the implementation.

Each meaningful AI development session can add a short entry.

### Template

```text
## YYYY-MM-DD — Session

AI / Developer:
Task IDs:
Goal:

Changes made:
- 

Files changed:
- 

Validation:
- 

Problems discovered:
- 

Decisions made:
- 

Next step:
- 
```

### Current Log

```text
## 2026-10-20 — Authentication Foundation and Review MVP Planning

Developer:
Project owner with AI assistance

Goal:
Extend the backend foundation with authentication and prepare for a minimal frontend/recommendation demo.

Changes reported in the local working tree:
- Added authentication service with email normalization, validation, password hashing, duplicate-account handling and credential verification.
- Added POST /api/auth/register, POST /api/auth/login, POST /api/auth/logout and GET /api/auth/me.
- Registered the authentication blueprint and initialized Flask-WTF CSRF protection.
- Updated configuration for project-relative .env loading, session-cookie/CSRF settings and test database configuration.
- Added authentication service/route tests and adjusted shared test fixtures/recommendation tests.

Validation:
- Owner reports the full test suite passes (36 tests) after authentication changes.
- These changes were uncommitted locally at the latest checkpoint and are not confirmed on GitHub main.
- Local working tree had other modified/untracked files; do not run destructive cleanup commands.

Known gaps before frontend integration:
- Verify whether assessment creation and recommendation HTTP endpoints exist.
- Frontend POST requests must integrate with CSRF protection.
- Image/CNN is outside the October 22 MVP.

Next step:
- Inspect existing routes/templates/static files and agree on the minimal API contract before implementing the frontend.

---

## 2026-09-24 — Project Setup

Developer:
Project team

Goal:
Prepare the repository and documentation foundation.

Changes made:
- Created initial Git repository.
- Created GitHub repository.
- Renamed default branch to `main`.
- Added `.gitignore`.
- Protected `.env` from Git tracking.
- Added `.env.example` as the safe configuration template.
- Created initial project documentation.
- Created `TASK.md`.
- Created `MEMORY.md`.

Validation:
- Initial commit created successfully.
- Project pushed to GitHub.
- `.env` is excluded from Git.
- `.env.example` is tracked.

Next step:
- Validate Flask foundation.
- Begin database/data foundation.

---

## 2026-10-11 — Flask Foundation and Initial Automated Tests

Developer:
Project team

Goal:
Validate the basic Flask application and introduce initial automated tests.

Changes made:
- Added automated tests for the homepage endpoint.
- Added automated tests for the health endpoint.
- Added an automated test for an unknown route.
- Documented the initial test coverage.

Files changed:
- `tests/test_app.py`
- `docs/MEMORY.md`

Validation:
- Ran `python -m pytest tests/test_app.py -v`.
- All 3 tests passed.

Current limitations:
- These tests cover basic Flask endpoints.
- Unit tests for core business services have not yet been completed.
- Database integration, authentication, and AI recommendation services remain future implementation work.

Next step:
- Continue building the application foundation.
- Update `TASK.md` as tasks are implemented and verified.
- Add unit tests when core services are implemented.
```
---

# 23. Release / Milestone History

Record major milestones.

| Date | Milestone | Result |
|---|---|---|
| 2026-09-24 | Repository initialized | Git repository created |
| 2026-09-24 | GitHub repository connected | Team collaboration enabled |
| 2026-09-24 | Initial documentation foundation | PRD, architecture, rules and design available |
| 2026-09-24 | Task tracker created | 180-task development plan established |
| 2026-09-24 | Project memory created | Persistent project context established |

---

# 24. Things We Must Not Forget

This is a quick-reference section for important constraints.

```text
1. Do not commit `.env`.
2. `.env.example` should remain safe to commit.
3. Do not develop directly on `main`.
4. Use feature branches and Pull Requests.
5. Read TASK.md before starting significant work.
6. Read MEMORY.md before making significant changes.
7. Follow RULES.md when implementation decisions are unclear.
8. Keep routes thin; business logic belongs in services.
9. Keep ML training separate from inference.
10. Keep trained model artifacts separate from ML source code.
11. Recommendations must respect hard constraints.
12. Budget 0 must not create fabricated products or unsafe DIY advice.
13. Image analysis must be confidence-aware.
14. Do not present the platform as a medical diagnosis system.
15. Use curated knowledge for safety and home-care guidance.
16. Do not invent product, ingredient or environmental data.
17. Chatbot responses should use actual platform capabilities.
18. Generated code is not automatically completed work.
19. Test before marking tasks complete.
20. Update TASK.md and MEMORY.md when important project state changes.
```

---

# 25. How to Update MEMORY.md

When something important happens:

### If a requirement changes

Add it to:

```text
Important Project Decisions
```

### If implementation changes

Add it to:

```text
Changes Log
```

### If something unexpected is discovered

Add it to:

```text
Important Discoveries
```

### If there is a bug

Add it to:

```text
Known Bugs
```

### If something cannot currently be implemented

Add it to:

```text
Known Limitations
```

### If there is a temporary shortcut

Add it to:

```text
Technical Debt
```

### If development is blocked

Add it to:

```text
Blockers
```

### If the architecture changes

Update:

```text
Architecture Change Log
```

### If the database changes

Update:

```text
Database Change Log
```

### If an AI/ML model changes

Update:

```text
ML Model Memory
```

### If an AI coding session completes meaningful work

Add:

```text
Session / AI Work Log
```

---

# 26. Relationship With Other Project Documents

| File | Main Purpose |
|---|---|
| `PRD.md` | What the product should do |
| `ARCHITECTURE.md` | How the system is structured |
| `RULES.md` | Rules the AI/developers must follow |
| `DESIGN.md` | How the product should look and behave |
| `TASK.md` | What needs to be built and completion progress |
| `MEMORY.md` | What has happened, changed, been decided and discovered |

### Simple mental model

```text
PRD
"What are we building?"

ARCHITECTURE
"How is it structured?"

RULES
"What rules must we follow?"

DESIGN
"How should it look and feel?"

TASK
"What do we need to build next?"

MEMORY
"What has happened so far?"
```

---

# 27. Final AI Instruction

Before changing the project, the AI should ask itself:

```text
What is the current state?
What task am I working on?
What dependencies exist?
What decisions have already been made?
What previous changes could affect this?
What files currently implement this?
What must not be changed?
How will I validate the change?
What should be recorded after the change?
```

Then:

```text
Inspect → Plan → Implement → Validate → Update TASK.md → Update MEMORY.md
```

> **MEMORY.md is the project's continuity layer. Keep it accurate, concise and current.**
