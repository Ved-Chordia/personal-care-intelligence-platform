# RULES.md
## Personal Care Intelligence Platform — AI Development Rules

**Version:** 1.0  
**Purpose:** Authoritative rulebook for any AI agent or developer building, modifying, testing, or reviewing this project.

---

# 1. Purpose

This project is being developed primarily through AI-assisted/vibe coding.

The AI must treat this document as a **development contract**, not optional advice.

Before making major changes, the AI must read:
- `RULES.md`
- `PRD.md`
- `ARCHITECTURE.md`
- `DESIGN.md`
- `TASK.md`
- `MEMORY.md`

The AI must preserve existing functionality, follow the architecture, avoid unnecessary rewrites, and never silently change product requirements.

---

# 2. Source-of-Truth Hierarchy

Use this priority order when requirements conflict:

1. Explicit user requirement in the current task
2. `RULES.md`
3. `PRD.md`
4. `ARCHITECTURE.md`
5. Database/schema contracts
6. Automated tests
7. Existing implementation
8. General engineering conventions

If a conflict exists, identify it instead of silently guessing.

---

# 3. Core Product Principles

The platform is a **Personal Care Intelligence Platform**, not merely a chatbot.

Core journey:

**Understand → Assess → Analyze → Recommend → Plan → Follow → Track → Improve → Reassess**

Prioritize:
- Personalization
- Explainability
- Safety
- Practicality
- Budget awareness
- Environmental context
- Existing-routine awareness
- Long-term progress
- Modular AI
- User control

The chatbot is an interface/orchestration layer, not the entire product.

Use deterministic business rules where deterministic logic is more reliable than generative AI.

---

# 4. General Development Rules

## 4.1 Build Incrementally

Implement features in small vertical slices:

1. Data model
2. Backend service
3. API/route
4. Frontend
5. Validation
6. Error handling
7. Tests
8. Documentation

A UI alone does not constitute a complete feature.

## 4.2 Do Not Overengineer the MVP

Use a modular Flask monolith for the MVP.

Do not introduce microservices, Kubernetes, message brokers, or unnecessary distributed infrastructure unless a real requirement demands them.

## 4.3 Never Rewrite Working Code Without Reason

Before modifying existing code:
- Understand its purpose.
- Inspect dependencies.
- Check related routes/services/models/tests.
- Preserve existing behavior unless requirements changed.

## 4.4 No Fake Functionality

Never present mock behavior as real functionality.

Do not:
- Return random AI predictions.
- Invent product prices or availability.
- Pretend a sale notification was sent.
- Claim a model exists when it does not.
- Create buttons that appear functional but do nothing.

Clearly label unfinished functionality as `planned`, `mock`, `demo`, or `placeholder`.

---

# 5. Technology Standards

## Backend
Use:
- Python
- Flask

Flask handles routing, APIs, authentication/session handling, application logic, ML integration, and database interaction.

Do not introduce another backend framework without explicit approval.

## Frontend
Use:
- HTML
- CSS
- JavaScript
- Bootstrap where useful

Prefer Flask templates for the MVP.

Do not introduce React/Vue/Angular/Next.js unless explicitly approved.

## Database
Primary database:
- MySQL

Use:
- Normalized relational tables
- Primary keys
- Foreign keys
- Appropriate indexes
- Schema/migration scripts
- Parameterized queries or ORM mechanisms

Never hard-code credentials.

## Machine Learning
Use:
- Scikit-learn for traditional ML
- A suitable deep-learning framework for CNNs
- NumPy/Pandas for data processing

Planned components:
- CNN for supported image classification
- Random Forest for structured prediction/classification
- Cosine Similarity for profile/product matching
- Rule/constraint layer for safety, budget, availability, compatibility, and environment

Keep ML code separate from Flask routes.

## Scheduling
Use APScheduler or another lightweight scheduler for:
- Deal checks
- Reminder generation
- Progress check-ins
- Notification preparation

Scheduled jobs should be idempotent where practical.

## Email
Use Flask-Mail or SMTP.

Never hard-code passwords, tokens, API keys, or secret keys.

---

# 6. Python Coding Standards

Follow PEP 8.

Use:
- `snake_case` for functions, variables, and modules
- `PascalCase` for classes
- `UPPER_CASE` for constants

Prefer small single-responsibility functions.

Use type hints for important service functions where practical.

Use docstrings for complex or non-obvious modules/functions.

Avoid deeply nested conditionals.

---

# 7. Flask Architecture Rules

Use this separation:

```text
routes → services → models/database
             ↓
            ml/
             ↓
       knowledge/data
```

## Routes

Routes should:
- Validate request input
- Authenticate/authorize
- Call services
- Return responses

Routes should NOT contain large business logic.

## Services

Business logic belongs primarily in `services/`.

Services may coordinate:
- Database operations
- ML inference
- Rule engines
- Knowledge base
- External integrations

Services should not depend on HTML templates.

---

# 8. Machine Learning Rules

## 8.1 Separate Training and Inference

Training and production inference must be separate.

```text
ml/
├── cnn/
│   ├── train.py
│   ├── model.py
│   ├── preprocessing.py
│   ├── inference.py
│   └── evaluate.py
├── random_forest/
│   ├── train.py
│   ├── preprocessing.py
│   ├── inference.py
│   └── evaluate.py
└── recommendation/
    ├── similarity.py
    ├── ranking.py
    ├── scoring.py
    └── feature_engineering.py
```

The application should load trained models rather than retraining them on every request.

## 8.2 Model Artifacts

Keep trained artifacts separate:

```text
trained_models/
├── cnn/
├── random_forest/
└── encoders/
```

## 8.3 Model Metadata

Production models should have identifiable:
- Model name
- Version
- Training date
- Dataset version
- Supported classes
- Evaluation metrics

Never silently replace a model with an incompatible one.

## 8.4 Confidence

Where supported, return prediction confidence.

Low-confidence results must not be presented as certain facts.

---

# 9. Image Analysis Rules

Image pipeline:

```text
Upload
 ↓
Validation
 ↓
File/type/size check
 ↓
Preprocessing
 ↓
Model inference
 ↓
Confidence evaluation
 ↓
Supported result
 ↓
Recommendation/rule engine
```

Requirements:
- Validate file type and size.
- Reject unsupported files.
- Never trust client-provided filenames.
- Use safe storage paths.
- Avoid public exposure of private uploads.
- Define retention/deletion behavior.

Image analysis is informational classification, not definitive medical diagnosis.

---

# 10. Recommendation Engine Rules

Recommendations must not come directly from one ML prediction.

Use:

```text
User Profile
    ↓
Assessment
    ↓
Image/Structured Analysis
    ↓
Environment Context
    ↓
Candidate Products
    ↓
Budget Filtering
    ↓
Compatibility/Safety Rules
    ↓
Similarity Scoring
    ↓
Ranking
    ↓
Explanation
```

Recommendations should include understandable reasons.

Example:

```text
Recommended because:
- Matches your selected profile
- Fits your budget
- Matches your selected concern
- Is compatible with your routine
- Is available in the relevant region
```

Do not claim a product is objectively “best.”

---

# 11. Budget Rules

Budget is a constraint.

If budget is `₹0`, prioritize:
- Existing products
- Routine optimization
- Free/low-cost guidance
- Safe, curated home-care guidance

Do not invent unsafe DIY remedies because the budget is zero.

If a recommendation exceeds budget, state that clearly.

---

# 12. Home-Care Guidance Rules

Home-care guidance should come from the curated knowledge base wherever possible.

Do not allow unrestricted generative AI to invent remedies.

Consider:
- Safety
- Relevant skin/hair/scalp context
- Frequency
- Irritation risk
- Known contraindications
- Stop conditions

Never promise guaranteed results, permanent cures, or instant transformations.

---

# 13. Product Data Rules

Use structured product records containing, where applicable:

- Product ID
- Brand
- Product name
- Category/subcategory
- Price
- Ingredients
- Attributes
- Target concerns
- Compatibility
- Availability
- Marketplace
- Product URL
- Last verified timestamp
- Data source

Never fabricate product data.

Manually entered MVP data should be identifiable as curated/demo data internally.

---

# 14. Deal Intelligence Rules

Distinguish between:
- Current verified price
- Previous recorded price
- Sale status
- Last checked time

Do not claim a product is on sale unless supported by the data source.

Manual deal data is acceptable for MVP.

Future marketplace integrations should use legitimate APIs, affiliate feeds, or permitted data sources.

Do not make the core system dependent on fragile scraping.

---

# 15. Environment Intelligence Rules

Possible environmental inputs:
- State
- City
- Water hardness
- TDS where available
- Humidity
- Climate
- Pollution
- UV
- Season

MVP may use state-level water-hardness information.

Never present regional estimates as precise household measurements.

Clearly distinguish user-provided/measured information from estimated regional information.

---

# 16. Ingredient Intelligence Rules

Support:
- Ingredient identification
- Ingredient purpose
- Product ingredient comparison
- Compatibility checks
- Routine duplication detection
- Supported ingredient conflicts

Avoid absolute claims such as “always safe.”

Keep statements contextual and evidence-aware.

---

# 17. Routine Builder Rules

Support:
- Morning routine
- Night routine
- Weekly routine
- Product order
- Frequency
- Usage notes
- Reminders

Check for obvious duplication/conflicts.

Do not blindly add more products. The goal is a manageable routine.

---

# 18. Progress Tracking Rules

Possible progress signals:
- Self-reported condition
- Adherence
- Notes
- Routine completion
- Optional images
- User feedback
- Timeline

Compare users primarily against their own previous state.

Do not claim arbitrary percentages of improvement without a validated measurement method.

---

# 19. Roadmap Rules

A roadmap may contain:

```text
Phase
Goal
Actions
Frequency
Expected observation
Check-in date
Progress indicator
```

Never promise guaranteed timelines or outcomes.

---

# 20. Chatbot Rules

The chatbot is an orchestration layer.

Preferred flow:

```text
User Message
     ↓
Intent / Context Detection
     ↓
Relevant Tool/Service
     ↓
Structured Result
     ↓
Natural Language Response
```

Potential tools:
- `analyze_image`
- `get_profile`
- `get_environment`
- `get_products`
- `compare_products`
- `check_ingredients`
- `build_routine`
- `get_progress`
- `get_deals`
- `create_reminder`

The chatbot must respect user constraints and must not bypass safety or deterministic business logic.

---

# 21. Long-Term AI Agent Rules

The future agent should be a tool-using orchestrator, not an unrestricted autonomous system.

```text
User
 ↓
Agent
 ↓
Determine required information
 ↓
Call tools
 ↓
Validate results
 ↓
Apply constraints
 ↓
Generate response
```

The agent must never:
- Invent database records
- Invent prices
- Invent model predictions
- Override safety rules
- Override user constraints
- Claim an external action occurred when it did not

---

# 22. Knowledge Base Rules

Keep curated knowledge separate from application code:

```text
knowledge/
├── personal_care_rules.json
├── ingredients.json
├── home_care_guidance.json
├── safety_rules.json
└── routine_rules.json
```

Where practical, knowledge entries should include:
- Identifier
- Category
- Source
- Version
- Last reviewed date

---

# 23. Project Structure Rules

Use this default structure:

```text
personal-care-ai/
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
│
├── ml/
│   ├── cnn/
│   ├── random_forest/
│   └── recommendation/
│
├── trained_models/
├── knowledge/
│
├── data/
│   ├── raw/
│   ├── processed/
│   ├── products/
│   ├── water_quality/
│   └── environmental/
│
├── jobs/
│
├── database/
│   ├── schema.sql
│   ├── seed.sql
│   └── migrations/
│
├── templates/
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── uploads/
├── tests/
└── docs/
```

Do not create random top-level folders without architectural justification.

---

# 24. Naming Rules

Use descriptive names.

Good:
```text
recommendation_service.py
environment_service.py
product_checker.html
```

Bad:
```text
stuff.py
logic2.py
final_final.py
temp.py
newmodel.py
```

Never use `final.py`, `final2.py`, `latest.py`, `working.py`, or `test123.py` as permanent project names.

---

# 25. Database Rules

Always:
- Use parameterized queries/ORM mechanisms.
- Validate input.
- Enforce relationships.
- Add appropriate indexes.
- Handle transaction failures.
- Avoid N+1 queries where practical.

Never construct SQL using direct string interpolation from user input.

---

# 26. Authentication and Authorization

Rules:
- Never store passwords in plaintext.
- Use secure password hashing.
- Protect sessions/tokens.
- Require authentication for private routes.
- Users may access only their own private records.
- Administrative functionality requires explicit authorization.

Never store credentials or secrets in source code.

---

# 27. Environment Variables

Use `.env` locally.

Example:

```text
SECRET_KEY=
DATABASE_URL=
MYSQL_HOST=
MYSQL_USER=
MYSQL_PASSWORD=
MAIL_SERVER=
MAIL_PORT=
MAIL_USERNAME=
MAIL_PASSWORD=
```

Never commit `.env`.

Maintain `.env.example` with variable names only.

---

# 28. Git Rules

Use Git from the beginning.

Prefer logical commits:

```text
feat: add recommendation service
fix: validate image uploads
test: add budget filtering tests
docs: update architecture
refactor: separate product service
```

Never commit:
- `.env`
- Passwords/API keys
- Private user images
- Temporary files
- Unnecessary large datasets
- Python cache files
- Local secrets

---

# 29. Testing Rules

Every major feature should have tests.

At minimum cover:
- Authentication
- Profile
- Assessment
- Recommendations
- Budget filtering
- Product compatibility
- Routines
- Progress
- API responses
- Error conditions

Test both happy paths and edge cases:
- Empty input
- Missing fields
- Invalid image
- Negative budget
- Unknown product
- Unauthenticated request
- Low-confidence prediction
- Database failure

---

# 30. Error Handling Rules

Never expose raw stack traces to end users in production.

Use understandable messages.

Technical details belong in logs.

Do not hide errors during development.

---

# 31. Logging Rules

Log:
- Errors
- Important system events
- Job execution
- Model loading failures
- External-service failures

Never log:
- Passwords
- Tokens
- API secrets
- Full private image data
- Sensitive personal information unnecessarily

---

# 32. Security Rules

Validate:
- File uploads
- Form input
- API input
- IDs
- URLs
- Authentication state

Consider protection against:
- SQL injection
- XSS
- CSRF
- Path traversal
- Unsafe file uploads
- Broken access control

Security is part of every feature, not a final-stage task.

---

# 33. Privacy Rules

Personal-care and facial data may be sensitive.

Follow data minimization.

For images:
- Validate
- Store securely
- Avoid public exposure
- Define retention/deletion behavior
- Do not use for model training without appropriate authorization

Users should eventually be able to understand and control stored data.

---

# 34. Safety Rules

The platform is not a medical diagnostic system.

Never claim:
- Definitive medical diagnosis
- Guaranteed cure
- Guaranteed treatment result
- Professional medical authority

For severe, persistent, rapidly worsening, painful, infected-looking, or otherwise concerning issues, recommend appropriate professional evaluation.

Clearly distinguish informational guidance from diagnosis/treatment.

---

# 35. UI/UX Rules

The interface should be:
- Clean
- Modern
- Responsive
- Mobile-friendly
- Accessible
- Consistent

Avoid excessive animations.

Every important action should provide:
- Loading state
- Success state
- Failure state
- Empty state

Forms must provide understandable validation.

---

# 36. API Rules

Use predictable endpoints.

Example:

```text
POST /api/auth/register
POST /api/auth/login

GET  /api/profile
PUT  /api/profile

POST /api/assessment
POST /api/image/analyze

GET  /api/products
POST /api/products/check

GET  /api/recommendations
POST /api/routines

GET  /api/roadmap
GET  /api/progress
GET  /api/deals

POST /api/chat
```

Use consistent JSON responses:

```json
{
  "success": true,
  "data": {},
  "message": "Operation completed successfully."
}
```

Use a consistent error structure as well.

---

# 37. External Integration Rules

Isolate external services behind service modules.

Do not scatter marketplace/email/API calls throughout routes.

External integrations must handle:
- Timeouts
- API failures
- Missing data
- Rate limits
- Authentication failures
- Temporary unavailability

The application should fail gracefully.

---

# 38. Performance Rules

Prioritize:

1. Correctness
2. Safety
3. Maintainability
4. Testability
5. Performance

Measure before optimizing.

Avoid unnecessary database queries and repeated model loading.

Load heavy ML models once where practical.

---

# 39. Documentation Rules

Maintain:

```text
docs/
├── PRD.md
├── ARCHITECTURE.md
├── DATABASE.md
├── API.md
└── ML.md
```

Update documentation whenever architecture or major behavior changes.

Documentation must not describe functionality that no longer exists.

---

# 40. AI/Vibe-Coding Workflow

Whenever an AI agent receives a task, follow:

## Step 1 — Understand
Read:
- `RULES.md`
- Relevant PRD section
- Relevant architecture section
- Existing implementation

## Step 2 — Inspect
Identify:
- Relevant files
- Dependencies
- Existing functions/classes
- Database relationships
- Tests

## Step 3 — Plan
Determine:
- What changes
- Which files change
- Why
- What may be affected

## Step 4 — Implement
Make the smallest coherent implementation.

## Step 5 — Validate
Run:
- Syntax checks
- Unit tests
- Relevant integration tests
- Manual flow checks where needed

## Step 6 — Review
Check:
- Security
- Imports/routes
- Database behavior
- Duplicate logic
- Secrets
- Fake functionality
- Documentation consistency

## Step 7 — Report
Tell the user:
- What changed
- Which files changed
- What was tested
- Limitations
- Remaining work

---

# 41. Do Not Guess

If critical information is missing, inspect the project or ask for clarification.

Examples:

**Unknown database schema:** inspect it first.

**Unavailable product data:** use a defined demo dataset and label it.

**Unconfigured external API:** implement the integration boundary and fallback behavior.

**Missing trained model:** do not pretend it exists.

---

# 42. Feature Completion Checklist

A feature is complete only when applicable:

- [ ] Requirement understood
- [ ] Architecture reviewed
- [ ] Database changes implemented
- [ ] Backend service implemented
- [ ] Route/API implemented
- [ ] Frontend implemented
- [ ] Validation implemented
- [ ] Error handling implemented
- [ ] Security considered
- [ ] Tests added
- [ ] Existing tests still pass
- [ ] Documentation updated
- [ ] No secrets committed
- [ ] No fake functionality
- [ ] User-facing behavior verified

---

# 43. MVP Priority

## Core
- User profile
- Assessment/questionnaire
- Product dataset
- MySQL database
- Structured recommendation engine
- Random Forest component
- Cosine Similarity
- Budget filtering
- Environmental/water context
- Recommendation explanations

## Strongly Recommended
- CNN image analysis
- Routine generation
- Personal roadmap
- Progress tracking
- Manual deal data
- Email notifications

## Optional / Later
- Advanced chatbot
- Ingredient comparison
- Product compatibility checker
- Advanced environmental intelligence
- Automated marketplace integrations
- Multiple specialized CNNs
- Full agentic orchestration

Optional features must not destabilize the core MVP.

---

# 44. Future Expansion Rules

The architecture should support future expansion into:

- Skin care
- Hair care
- Scalp care
- Body care
- Oral care
- Fragrance
- Lifestyle
- Environment
- Products
- Ingredients
- Routines
- Progress
- Deals

New domains should be modular additions rather than reasons to redesign the entire application.

---

# 45. Definition of Done

A feature is **done** when it is:

**Implemented + Integrated + Tested + Safe + Documented**

Not merely:

**Code written**

---

# 46. Final Rule

Optimize for:

> **A reliable, understandable, maintainable Personal Care Intelligence Platform — not the fastest possible code generation.**

When choosing between:
- More features vs. reliability → prioritize reliability.
- Cleverness vs. maintainability → prioritize maintainability.
- Automation vs. safety → prioritize safety.
- More products vs. personalization → prioritize personalization.
- AI generation vs. verified data → prioritize verified data.
- Short-term hacks vs. clean architecture → prioritize clean architecture.

Every implementation decision should move the project toward a platform that can grow from a college mini-project into a maintainable long-term product.
