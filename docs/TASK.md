# TASK.md

# Personal Care Intelligence Platform — Master Development Task Plan & Progress Tracker

**Version:** 1.1  
**Status:** Backend foundation implemented; frontend review MVP in progress

## Purpose

This file is the team's central development tracker. The project is divided into small, executable, verifiable tasks. A task is complete only after implementation and validation.

## Status Legend

- ⬜ Not Started
- 🟡 In Progress
- 🟢 Completed
- 🔴 Blocked

## Completion Formula

```text
Overall Progress = Completed Tasks / Total Tasks × 100
```

Initial plan: **180 tasks**. Current checked-task count: **33/180 (18.3%)**. This is checklist progress, not a measure of MVP readiness.

- Completed tasks count toward progress.
- In-progress and blocked tasks do not count as completed.
- Do not manually change percentages without recounting completed tasks.
- If scope changes, update the task list and recalculate the total.

## Master Dashboard

| Phase | Tasks | Completed | Progress |
|---|---:|---:|---:|
| Phase 0 — Project Foundation | 10 | 10 | 100% |
| Phase 1 — Database & Data Foundation | 12 | 8 | 67% |
| Phase 2 — Authentication & User Profile | 10 | 4 | 40% |
| Phase 3 — Assessment System | 10 | 1 | 10% |
| Phase 4 — Product Intelligence | 12 | 6 | 50% |
| Phase 5 — Recommendation Engine | 14 | 4 | 29% |
| Phase 6 — Environment Intelligence | 7 | 0 | 0% |
| Phase 7 — Image/CNN Intelligence | 12 | 0 | 0% |
| Phase 8 — Routine Builder | 9 | 0 | 0% |
| Phase 9 — Roadmap & Progress | 12 | 0 | 0% |
| Phase 10 — Ingredient & Compatibility Intelligence | 9 | 0 | 0% |
| Phase 11 — Deals & Notifications | 9 | 0 | 0% |
| Phase 12 — Chatbot & AI Orchestration | 12 | 0 | 0% |
| Phase 13 — Frontend & UX Integration | 14 | 0 | 0% |
| Phase 14 — Security, Testing & Reliability | 12 | 0 | 0% |
| Phase 15 — Deployment & Documentation | 10 | 0 | 0% |
| Phase 16 — Final Integration & Release | 8 | 0 | 0% |
| **TOTAL** | **180** | **33** | **18.3%** |

---

## Phase 0 — Project Foundation

**Goal:** Establish a clean, runnable, team-ready Flask project.

- [x] **F0.1** Create project root structure — 🟢
- [x] **F0.2** Create Flask entry point — 🟢
- [x] **F0.3** Create `config.py` — 🟢
- [x] **F0.4** Create `requirements.txt` — 🟢
- [x] **F0.5** Create `.gitignore` — 🟢
- [x] **F0.6** Create `.env.example` — 🟢
- [x] **F0.7** Initialize Git repository and connect initial commit — 🟢
- [x] **F0.8** Add base Flask configuration and health check — 🟢
- [x] **F0.9** Configure development environment and local run — 🟢
- [x] **F0.10** Create complete setup instructions in README — 🟢

**Exit condition:** Application starts locally and the structure matches the architecture.

> Initial repository tasks F0.1–F0.7 have been established, but should still be validated against the Definition of Done before being counted in the master percentage.

## Phase 1 — Database & Data Foundation

- [x] **F1.1** Configure MySQL connection — 🟢
- [x] **F1.2** Create database schema — 🟢
- [x] **F1.3** Create users table/model — 🟢
- [x] **F1.4** Create profile table/model — 🟢
- [x] **F1.5** Create products table/model — 🟢
- [x] **F1.6** Create ingredients table/model — 🟢
- [x] **F1.7** Create assessments table/model — 🟢
- [ ] **F1.8** Create recommendations table/model
- [ ] **F1.9** Create routines, roadmaps and progress tables/models
- [ ] **F1.10** Create deals and notification tables/models
- [x] **F1.11** Add indexes and foreign-key constraints — 🟢
- [ ] **F1.12** Add seed/demo data and verify database operations

**Exit condition:** Schema and seed process work reliably and entities can be persisted and retrieved.

## Phase 2 — Authentication & User Profile

- [ ] **F2.1** Build registration UI
- [x] **F2.2** Build registration API/service — 🟢
- [x] **F2.3** Implement secure password hashing — 🟢
- [ ] **F2.4** Build login UI
- [x] **F2.5** Implement login/session handling — 🟢
- [x] **F2.6** Implement logout — 🟢
- [ ] **F2.7** Implement authentication middleware/decorators
- [ ] **F2.8** Build profile creation/editing
- [ ] **F2.9** Add preferences, budget, goals and personal-care fields
- [ ] **F2.10** Test private-data access control

**Exit condition:** A user can securely register, log in, log out and maintain a private profile.

## Phase 3 — Assessment System

- [ ] **F3.1** Define assessment questions and answer schema
- [x] **F3.2** Implement assessment database model — 🟢
- [ ] **F3.3** Build assessment UI
- [ ] **F3.4** Implement assessment progression
- [ ] **F3.5** Add answer validation
- [ ] **F3.6** Save assessment responses
- [ ] **F3.7** Support repeat/update assessments
- [ ] **F3.8** Generate structured assessment summary
- [ ] **F3.9** Connect assessment results to recommendation inputs
- [ ] **F3.10** Test incomplete, invalid and completed assessments

**Exit condition:** A completed assessment produces structured data usable by downstream services.

## Phase 4 — Product Intelligence

- [x] **F4.1** Finalize product schema — 🟢
- [ ] **F4.2** Implement product CRUD
- [ ] **F4.3** Build product dataset/import pipeline
- [ ] **F4.4** Add product categories
- [x] **F4.5** Add price and marketplace fields — 🟢
- [x] **F4.6** Add product-ingredient relationships — 🟢
- [x] **F4.7** Add compatibility attributes — 🟢
- [x] **F4.8** Add target concerns/needs — 🟢
- [x] **F4.9** Add availability and source metadata — 🟢
- [ ] **F4.10** Implement product search/filter
- [ ] **F4.11** Build product-detail service/UI data
- [ ] **F4.12** Validate catalog data and prevent fabricated product information

**Exit condition:** The platform has a reliable structured product catalog.

## Phase 5 — Recommendation Engine

- [ ] **F5.1** Define recommendation input schema
- [ ] **F5.2** Define recommendation output schema
- [x] **F5.3** Implement candidate retrieval — 🟢
- [x] **F5.4** Implement budget filtering — 🟢
- [ ] **F5.5** Implement profile compatibility filtering
- [x] **F5.6** Implement concern/category filtering — 🟢
- [ ] **F5.7** Implement environment-aware filtering
- [ ] **F5.8** Build recommendation feature engineering
- [ ] **F5.9** Implement Cosine Similarity matching
- [ ] **F5.10** Implement recommendation scoring
- [ ] **F5.11** Implement ranking
- [ ] **F5.12** Generate recommendation explanations
- [ ] **F5.13** Store recommendation history
- [x] **F5.14** Test edge cases and constraints — 🟢

**Important:** Budget `0` means free/low-cost guidance and existing products where appropriate, not invented products or arbitrary DIY remedies.

**Exit condition:** Recommendations respect user context, budget, compatibility, environment and safety constraints and provide explanations.

## Phase 6 — Environment Intelligence

- [ ] **F6.1** Create environmental data schema
- [ ] **F6.2** Add state-level water-hardness dataset
- [ ] **F6.3** Implement environmental lookup service
- [ ] **F6.4** Connect user state/location context
- [ ] **F6.5** Integrate environment into recommendations
- [ ] **F6.6** Build environment information UI card
- [ ] **F6.7** Clearly distinguish estimates from measured values

**Exit condition:** Environmental context is used responsibly without unsupported precision.

## Phase 7 — Image/CNN Intelligence

- [ ] **F7.1** Define supported image-analysis categories
- [ ] **F7.2** Define permitted/appropriate training data
- [ ] **F7.3** Build image dataset pipeline
- [ ] **F7.4** Implement preprocessing
- [ ] **F7.5** Implement CNN architecture
- [ ] **F7.6** Train CNN model
- [ ] **F7.7** Evaluate model and metrics
- [ ] **F7.8** Store versioned model artifact
- [ ] **F7.9** Implement inference service
- [ ] **F7.10** Implement secure image upload and validation
- [ ] **F7.11** Build confidence-aware image result UI
- [ ] **F7.12** Connect supported image results to recommendation/rule layer

**Safety:** Image analysis must not be presented as medical diagnosis. Low-confidence and unsupported states must be handled explicitly.

**Exit condition:** A valid image passes validation, versioned inference and confidence-aware downstream handling.

## Phase 8 — Routine Builder

- [ ] **F8.1** Create routine data model
- [ ] **F8.2** Define morning/night/weekly structure
- [ ] **F8.3** Implement routine generation
- [ ] **F8.4** Add ordering and usage instructions
- [ ] **F8.5** Add frequency and scheduling rules
- [ ] **F8.6** Detect duplicate/conflicting routine steps
- [ ] **F8.7** Build routine UI
- [ ] **F8.8** Support routine editing and completion tracking
- [ ] **F8.9** Test routine against budget, compatibility and constraints

**Exit condition:** Users can generate, view, edit and follow a personalized routine.

## Phase 9 — Roadmap & Progress

- [ ] **F9.1** Create roadmap data model
- [ ] **F9.2** Define phases, goals and actions
- [ ] **F9.3** Generate personalized roadmap
- [ ] **F9.4** Build roadmap UI
- [ ] **F9.5** Create progress data model
- [ ] **F9.6** Implement progress entries
- [ ] **F9.7** Implement adherence tracking
- [ ] **F9.8** Support optional progress images
- [ ] **F9.9** Support notes/self-report
- [ ] **F9.10** Build timeline/charts
- [ ] **F9.11** Implement reassessment/check-in flow
- [ ] **F9.12** Test roadmap and progress journeys

**Exit condition:** Users have a roadmap, can record progress and can reassess over time.

## Phase 10 — Ingredient & Compatibility Intelligence

- [ ] **F10.1** Finalize ingredient schema
- [ ] **F10.2** Build curated ingredient knowledge base
- [ ] **F10.3** Implement ingredient lookup
- [ ] **F10.4** Display product ingredients
- [ ] **F10.5** Build product comparison
- [ ] **F10.6** Detect duplicate/redundant actives
- [ ] **F10.7** Implement compatibility/conflict rules
- [ ] **F10.8** Build ingredient/compatibility UI
- [ ] **F10.9** Test compatibility and fallback behavior

**Exit condition:** Users can inspect, compare and evaluate ingredient compatibility using curated knowledge.

## Phase 11 — Deals & Notifications

- [ ] **F11.1** Create deal schema
- [ ] **F11.2** Create curated/demo deal dataset
- [ ] **F11.3** Implement deal service
- [ ] **F11.4** Build deals UI
- [ ] **F11.5** Implement price-change detection
- [ ] **F11.6** Implement notification preferences
- [ ] **F11.7** Implement email notification service
- [ ] **F11.8** Implement scheduled deal/reminder jobs
- [ ] **F11.9** Test delivery, duplicates and failure handling

**External integration rule:** Prefer legitimate APIs/affiliate integrations or curated/manual data rather than making the core system dependent on unstable scraping.

**Exit condition:** Users can opt in to reliable scheduled deal/reminder notifications.

## Phase 12 — Chatbot & AI Orchestration

- [ ] **F12.1** Define chatbot architecture and context
- [ ] **F12.2** Build chat UI
- [ ] **F12.3** Implement chat service
- [ ] **F12.4** Implement user-context retrieval
- [ ] **F12.5** Add recommendation tool
- [ ] **F12.6** Add product/ingredient tools
- [ ] **F12.7** Add routine/progress tools
- [ ] **F12.8** Add environment/deal tools
- [ ] **F12.9** Add image-analysis tool
- [ ] **F12.10** Build structured tool-result cards
- [ ] **F12.11** Enforce safety and platform constraints
- [ ] **F12.12** Test hallucination and unsupported-capability cases

**Exit condition:** Chat orchestrates actual platform modules and does not invent unsupported capabilities.

## Phase 13 — Frontend & UX Integration

- [ ] **F13.1** Implement global design tokens
- [ ] **F13.2** Implement typography and spacing system
- [ ] **F13.3** Build reusable UI components
- [ ] **F13.4** Build responsive navigation
- [ ] **F13.5** Build landing/home page
- [ ] **F13.6** Build dashboard
- [ ] **F13.7** Build assessment interface
- [ ] **F13.8** Build recommendations interface
- [ ] **F13.9** Build routine interface
- [ ] **F13.10** Build roadmap/progress interface
- [ ] **F13.11** Build product/ingredient/deal interfaces
- [ ] **F13.12** Build profile/settings interface
- [ ] **F13.13** Implement loading, error, success and empty states
- [ ] **F13.14** Perform responsive, accessibility and design QA

**Exit condition:** The interface is coherent, responsive, accessible and consistent with `DESIGN.md`.

## Phase 14 — Security, Testing & Reliability

- [ ] **F14.1** Perform authentication/authorization audit
- [ ] **F14.2** Perform input-validation audit
- [ ] **F14.3** Audit image-upload security
- [ ] **F14.4** Audit SQL/database security
- [ ] **F14.5** Audit secrets/environment configuration
- [ ] **F14.6** Implement unit-test coverage for core services
- [ ] **F14.7** Implement integration/API tests
- [ ] **F14.8** Test complete end-to-end user journeys
- [ ] **F14.9** Test failure and recovery behavior
- [ ] **F14.10** Audit logging, privacy and security behavior
- [ ] **F14.11** Perform performance sanity checks
- [ ] **F14.12** Perform final safety/content review

**Exit condition:** Core tests pass and no known critical security/reliability blockers remain.

## Phase 15 — Deployment & Documentation

- [ ] **F15.1** Create production configuration
- [ ] **F15.2** Define production environment variables
- [ ] **F15.3** Configure production database
- [ ] **F15.4** Configure static and upload handling
- [ ] **F15.5** Configure scheduler/background jobs
- [ ] **F15.6** Write deployment instructions
- [ ] **F15.7** Complete `DATABASE.md`
- [ ] **F15.8** Complete `API.md`
- [ ] **F15.9** Complete `ML.md`
- [ ] **F15.10** Finalize README/setup documentation

**Exit condition:** A new developer can reproduce setup and deployment from the documentation.

## Phase 16 — Final Integration & Release

- [ ] **F16.1** Verify clean database setup
- [ ] **F16.2** Verify clean application setup
- [ ] **F16.3** Test registration → assessment → profile → recommendations → progress
- [ ] **F16.4** Test recommendation → routine → roadmap → progress
- [ ] **F16.5** Test image → analysis → recommendation
- [ ] **F16.6** Test deal → notification journey
- [ ] **F16.7** Test chatbot → real platform tools/services
- [ ] **F16.8** Perform final release audit

**Exit condition:** The implemented product works coherently from a clean setup through the major user journeys.

---

## Dependency Map

```text
Project Foundation
        ↓
Database & Data Foundation
        ↓
Authentication & Profile
        ↓
Assessment
        ↓
Product Intelligence
        ↓
Recommendation Engine
        ↓
Environment Intelligence
        ↓
Image/CNN Intelligence
        ↓
Routine Builder
        ↓
Roadmap & Progress
        ↓
Ingredient & Compatibility
        ↓
Deals & Notifications
        ↓
Chatbot & AI Orchestration
        ↓
Frontend & UX Integration
        ↓
Security / Testing / Reliability
        ↓
Deployment & Documentation
        ↓
Final Integration & Release
```

Some tasks can run in parallel after their dependencies exist. Do not bypass dependencies by assuming functionality that has not been implemented.

## Team Ownership Template

| Task ID | Owner | Status | Branch | Notes |
|---|---|---|---|---|
| F0.8 | — | ⬜ | — | — |
| F1.1 | — | ⬜ | — | — |
| F4.3 | — | ⬜ | — | — |
| F5.8 | — | ⬜ | — | — |

Update ownership as work is assigned.

## Task Execution Record

For significant tasks, record:

```text
Task ID:
Owner:
Status:
Branch:
Files affected:
Dependencies:
Implementation:
Validation:
Notes:
```

## Git Team Workflow

```text
main
│
├── feature/<task-name>
├── feature/<task-name>
├── feature/<task-name>
└── feature/<task-name>
```

- Do not directly develop on `main`.
- Create a feature branch for meaningful work.
- Pull the latest `main` before starting new work.
- Make small, meaningful commits.
- Push the feature branch and open a Pull Request.
- Review and test before merging.
- Update `TASK.md` when work is completed.

## AI/Vibe-Coding Workflow

```text
Understand → Inspect → Plan → Implement → Validate → Review → Report → Update TASK.md
```

Before implementing a task with AI assistance, refer to:

```text
PRD.md
ARCHITECTURE.md
RULES.md
DESIGN.md
TASK.md
```

Never treat generated code as automatically complete.

## Definition of Done

A task may be marked 🟢 Completed only when applicable requirements are satisfied:

- [ ] Required implementation exists.
- [ ] Existing functionality has not been unnecessarily broken.
- [ ] Dependencies are satisfied.
- [ ] Appropriate validation/testing was performed.
- [ ] No fake or placeholder behavior is being treated as finished functionality.
- [ ] Security/privacy requirements are respected.
- [ ] Documentation is updated when necessary.
- [ ] `TASK.md` is updated.
- [ ] Changes are committed to the appropriate branch.
- [ ] Pull Request is reviewed before merging into `main`.

## What Does NOT Count as Completion?

```text
❌ AI generated the code
❌ A file was created
❌ UI exists but backend is missing
❌ Backend exists but has not been tested
❌ Mock data is treated as production data
❌ A button exists but the underlying function does nothing
❌ A model file exists but inference is not integrated
❌ Recommendations bypass constraints
❌ Chatbot answers without using actual platform capabilities
```

## Scope Change Rule

If the project changes during development:

1. Add or modify the task explicitly.
2. Record why the scope changed.
3. Update dependencies if required.
4. Recalculate total tasks.
5. Recalculate project completion percentage.

## Project Completion Criteria

The project reaches 100% only when all required tracker tasks are complete, core user journeys work, the database is stable, authentication and privacy controls work, assessment and product intelligence are integrated, recommendations respect constraints, supported image analysis is confidence-aware, routines/roadmaps/progress work, ingredient compatibility works, notifications work where in scope, the chatbot uses real platform capabilities, the frontend matches the design, security/testing are reviewed, documentation is current, clean setup/deployment is reproducible, and no critical blockers remain.

## Current Status

```text
PROJECT STATUS

Overall: 33 / 180 checked tasks (18.3%; checklist progress only)

Foundation:              100%
Database:                67%
Authentication/Profile:  40%
Assessment:              10%
Products:                50%
Recommendations:         29%
Environment:             0%
CNN/Image:               0%
Routine:                 0%
Roadmap/Progress:        0%
Ingredients:             0%
Deals/Notifications:     0%
Chatbot/Agent:           0%
Frontend/UX:             0%
Security/Testing:        0%
Deployment:              0%
Final Integration:       0%
```

The checked task statuses reflect the implementation work recorded in this tracker. Overall percentage is calculated from checked tasks (33/180) and does not imply the review MVP is complete. Authentication and recommendation improvements were merged into `main` via PR #8 (merge commit `97b1834`).

## Next Recommended Work

1. Inspect existing Flask routes, templates and static assets before creating frontend files.
2. Verify whether assessment creation and recommendation HTTP endpoints exist; agree on an API contract if either is missing.
3. Build a minimal responsive HTML/CSS/JavaScript assessment-to-recommendation flow within the existing Flask structure.
4. Use a small, source-verified product catalog.
5. Test success, validation errors, empty results, budget filtering, authentication/session and CSRF behavior.
6. Prepare the October 22 review walkthrough. Defer image/CNN analysis to the next review.

# Final Principle

> Build one verified building block at a time.

The goal is not to generate the largest amount of code as quickly as possible. The goal is to build a reliable, understandable and maintainable Personal Care Intelligence Platform where every completed task contributes to a working product.
