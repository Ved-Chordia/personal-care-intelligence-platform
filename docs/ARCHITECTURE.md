# ARCHITECTURE --- Personal Care Intelligence Platform

**Document Version:** 1.0\
**Project:** Personal Care Intelligence Platform\
**Architecture Type:** Layered + Modular AI/ML Web Architecture\
**Primary Deployment Target:** College MVP Web Application\
**Long-Term Direction:** Extensible Personal Care Intelligence Platform

------------------------------------------------------------------------

# 1. Architecture Overview

The Personal Care Intelligence Platform is designed as a modular,
layered web application.

The architecture separates:

1.  Presentation
2.  Application/API
3.  AI and data processing
4.  Personalization and recommendation
5.  Data persistence
6.  Background jobs and notifications
7.  External data/integration services

The architecture is intentionally designed so that the college MVP can
remain manageable while additional personal-care domains and AI-agent
capabilities can be added later.

## High-Level Architecture

``` text
┌───────────────────────────────────────────────────────────────────────┐
│                         PRESENTATION LAYER                            │
│                                                                       │
│  Web UI   │   Assessment   │   Image Upload   │   Chatbot   │ Profile │
│  Dashboard │ Product Checker │ Roadmap │ Progress │ Deals             │
└────────────────────────────────┬──────────────────────────────────────┘
                                 │
                                 ▼
┌───────────────────────────────────────────────────────────────────────┐
│                        FLASK APPLICATION LAYER                        │
│                                                                       │
│ Routes │ Authentication │ APIs │ Validation │ Sessions │ Error Handle │
└────────────────────────────────┬──────────────────────────────────────┘
                                 │
                                 ▼
┌───────────────────────────────────────────────────────────────────────┐
│                    PERSONAL CARE INTELLIGENCE LAYER                   │
│                                                                       │
│ Profile Context │ Assessment │ CNN │ Random Forest │ Similarity      │
│ Rules │ Ingredient Engine │ Budget Engine │ Environment Engine       │
└────────────────────────────────┬──────────────────────────────────────┘
                                 │
                                 ▼
┌───────────────────────────────────────────────────────────────────────┐
│                     RECOMMENDATION / JOURNEY LAYER                   │
│                                                                       │
│ Product Ranking │ Routine Builder │ Roadmap │ Progress │ Feedback     │
└────────────────────────────────┬──────────────────────────────────────┘
                                 │
                                 ▼
┌───────────────────────────────────────────────────────────────────────┐
│                           DATA LAYER                                  │
│                                                                       │
│ MySQL │ Product Data │ Ingredients │ Water │ Users │ Deals           │
│ Routines │ Roadmaps │ Progress │ Recommendations │ Feedback          │
└────────────────────────────────┬──────────────────────────────────────┘
                                 │
                 ┌───────────────┴────────────────┐
                 ▼                                ▼
┌───────────────────────────────┐    ┌─────────────────────────────────┐
│ BACKGROUND / ENGAGEMENT LAYER │    │ EXTERNAL DATA / SERVICES        │
│                               │    │                                 │
│ APScheduler │ Email │ Alerts  │    │ Product Sources │ Deal Sources  │
│ Check-ins │ Scheduled Jobs    │    │ Future APIs │ Environmental Data│
└───────────────────────────────┘    └─────────────────────────────────┘
```

------------------------------------------------------------------------

# 2. Architectural Principles

## 2.1 Modular Design

Each major capability should exist as an independent module.

For example:

``` text
CNN
Recommendation
Ingredient
Roadmap
Progress
Deals
```

should not be tightly coupled to the Flask routes.

This allows individual components to be replaced or improved without
rewriting the entire application.

## 2.2 Separation of Concerns

The frontend should not contain machine-learning logic.

The ML layer should not directly handle HTML rendering.

The database layer should not contain recommendation decisions.

Instead:

``` text
UI
 ↓
API
 ↓
Service
 ↓
AI/ML
 ↓
Database
```

## 2.3 MVP-First Architecture

The architecture supports the complete product vision, but the first
implementation should activate only the modules required for the college
project.

## 2.4 Explainability

AI outputs should be passed through an explanation layer before being
displayed to the user.

## 2.5 Safety by Design

The architecture must distinguish:

``` text
AI Classification
Recommendation
Curated Knowledge
User Information
Medical Diagnosis
```

The system is not designed as a medical diagnosis platform.

------------------------------------------------------------------------

# 3. System Context

The user interacts with the platform through a browser.

``` text
                 ┌──────────────┐
                 │     USER     │
                 └──────┬───────┘
                        │
                        ▼
                 ┌──────────────┐
                 │   WEB UI     │
                 └──────┬───────┘
                        │ HTTP
                        ▼
                 ┌──────────────┐
                 │ FLASK APP    │
                 └──────┬───────┘
                        │
          ┌─────────────┼─────────────┐
          ▼             ▼             ▼
       AI/ML         MySQL        Scheduler
          │             │             │
          ▼             ▼             ▼
   Recommendations   User Data      Emails
```

------------------------------------------------------------------------

# 4. Layered Architecture

# 4.1 Presentation Layer

### Responsibility

The presentation layer handles all user interaction.

### Technologies

-   HTML
-   CSS
-   JavaScript
-   Bootstrap

### Components

``` text
/templates
    base.html
    index.html
    login.html
    register.html
    dashboard.html
    assessment.html
    upload.html
    recommendations.html
    routine.html
    roadmap.html
    progress.html
    product_checker.html
    deals.html
    profile.html
```

### Responsibilities

-   Collect user input
-   Display recommendations
-   Display model results
-   Upload images
-   Display roadmap
-   Display progress
-   Display deal alerts
-   Provide chatbot interface

The presentation layer should call Flask routes/API endpoints instead of
directly accessing the database.

------------------------------------------------------------------------

# 4.2 Flask Application Layer

### Responsibility

Acts as the central application controller.

### Main responsibilities

-   Routing
-   Request validation
-   Authentication
-   Session management
-   File-upload handling
-   API responses
-   Calling application services
-   Error handling

Conceptually:

``` text
Browser
   ↓
Flask Route
   ↓
Input Validation
   ↓
Service
   ↓
AI / Database
   ↓
Response
```

------------------------------------------------------------------------

# 5. API Architecture

The backend should expose modular endpoints.

## Authentication

``` text
POST /register
POST /login
POST /logout
```

## User

``` text
GET  /api/profile
PUT  /api/profile
```

## Assessment

``` text
POST /api/assessment
GET  /api/assessment
```

## Image Analysis

``` text
POST /api/analyze-image
GET  /api/analysis/<id>
```

## Recommendations

``` text
POST /api/recommendations
GET  /api/recommendations
```

## Products

``` text
GET /api/products
GET /api/products/<id>
```

## Product Compatibility

``` text
POST /api/product-check
```

## Routine

``` text
POST /api/routines
GET  /api/routines
PUT  /api/routines/<id>
```

## Roadmap

``` text
POST /api/roadmap
GET  /api/roadmap
PUT  /api/roadmap/<id>
```

## Progress

``` text
POST /api/progress
GET  /api/progress
```

## Deals

``` text
GET  /api/deals
POST /api/deals/track
```

## Chatbot

``` text
POST /api/chat
```

------------------------------------------------------------------------

# 6. Application Service Layer

Flask routes should not contain the complete business logic.

Recommended structure:

``` text
routes
   ↓
services
   ↓
repositories / models
```

Example:

``` text
/api/recommendations
        ↓
RecommendationService
        ↓
ProfileService
ProductService
MLService
BudgetService
EnvironmentService
        ↓
Recommendation Result
```

This makes the application easier to test and maintain.

------------------------------------------------------------------------

# 7. Project Folder Structure

personal-care-ai/
│
├── app.py
├── config.py
├── requirements.txt
├── .env
├── .gitignore
├── README.md
│
├── routes/
│   ├── __init__.py
│   ├── auth_routes.py
│   ├── profile_routes.py
│   ├── assessment_routes.py
│   ├── image_routes.py
│   ├── recommendation_routes.py
│   ├── product_routes.py
│   ├── routine_routes.py
│   ├── roadmap_routes.py
│   ├── progress_routes.py
│   ├── deal_routes.py
│   └── chat_routes.py
│
├── services/
│   ├── __init__.py
│   ├── profile_service.py
│   ├── assessment_service.py
│   ├── recommendation_service.py
│   ├── product_service.py
│   ├── ingredient_service.py
│   ├── environment_service.py
│   ├── routine_service.py
│   ├── roadmap_service.py
│   ├── progress_service.py
│   ├── deal_service.py
│   ├── notification_service.py
│   └── chat_service.py
│
├── models/
│   ├── __init__.py
│   ├── user.py
│   ├── product.py
│   ├── ingredient.py
│   ├── assessment.py
│   ├── recommendation.py
│   ├── routine.py
│   ├── roadmap.py
│   ├── progress.py
│   └── deal.py
│
├── ml/
│   │
│   ├── cnn/
│   │   ├── train.py
│   │   ├── model.py
│   │   ├── preprocessing.py
│   │   ├── inference.py
│   │   └── evaluate.py
│   │
│   ├── random_forest/
│   │   ├── train.py
│   │   ├── preprocessing.py
│   │   ├── inference.py
│   │   └── evaluate.py
│   │
│   └── recommendation/
│       ├── similarity.py
│       ├── ranking.py
│       ├── scoring.py
│       └── feature_engineering.py
│
├── trained_models/
│   ├── cnn/
│   │   └── skin_model/
│   │
│   ├── random_forest/
│   │   └── recommendation_model/
│   │
│   └── encoders/
│       └── feature_encoders/
│
├── knowledge/
│   ├── personal_care_rules.json
│   ├── ingredients.json
│   ├── home_care_guidance.json
│   ├── safety_rules.json
│   └── routine_rules.json
│
├── data/
│   │
│   ├── raw/
│   │   ├── skin/
│   │   ├── hair/
│   │   ├── scalp/
│   │   └── products/
│   │
│   ├── processed/
│   │   ├── skin/
│   │   ├── hair/
│   │   ├── scalp/
│   │   └── products/
│   │
│   ├── products/
│   │   ├── products.csv
│   │   └── product_attributes.csv
│   │
│   ├── water_quality/
│   │   └── water_quality.csv
│   │
│   └── environmental/
│       └── environmental_data.csv
│
├── jobs/
│   ├── __init__.py
│   ├── scheduler.py
│   ├── deal_jobs.py
│   └── reminder_jobs.py
│
├── database/
│   ├── schema.sql
│   ├── seed.sql
│   └── migrations/
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── assessment.html
│   ├── upload.html
│   ├── recommendations.html
│   ├── routine.html
│   ├── roadmap.html
│   ├── progress.html
│   ├── product_checker.html
│   ├── deals.html
│   ├── profile.html
│   └── chat.html
│
├── static/
│   ├── css/
│   │   ├── style.css
│   │   ├── dashboard.css
│   │   └── chatbot.css
│   │
│   ├── js/
│   │   ├── main.js
│   │   ├── assessment.js
│   │   ├── dashboard.js
│   │   ├── roadmap.js
│   │   ├── progress.js
│   │   └── chatbot.js
│   │
│   └── images/
│       ├── logo/
│       └── ui/
│
├── uploads/
│   └── .gitkeep
│
├── tests/
│   ├── __init__.py
│   ├── test_auth.py
│   ├── test_assessment.py
│   ├── test_recommendations.py
│   ├── test_products.py
│   ├── test_routines.py
│   ├── test_roadmap.py
│   ├── test_progress.py
│   └── test_api.py
│
└── docs/
    ├── PRD.md
    ├── ARCHITECTURE.md
    ├── DATABASE.md
    ├── API.md
    └── ML.md
    routes/
    "What URL/request came in?"

services/
    "What should the application do?"

models/
    "What does our database look like?"

ml/
    "How does the AI/ML work?"

knowledge/
    "What curated information/rules do we trust?"

data/
    "What datasets do we train/use?"

jobs/
    "What happens automatically in the background?"

templates/ + static/
    "What does the user see?"

tests/
    "Does everything work?"

# 8. AI and Machine Learning Layer

The AI layer contains multiple independent components.

``` text
┌───────────────────────────────────────────────┐
│              AI / ML LAYER                   │
│                                               │
│ CNN │ Random Forest │ Cosine Similarity       │
│ Rules │ Ingredient Matching │ Agent           │
└───────────────────────────────────────────────┘
```

------------------------------------------------------------------------

# 9. CNN Image Analysis Architecture

The CNN is responsible for supported image-classification tasks.

## Pipeline

``` text
User Image
    ↓
Upload Validation
    ↓
Image Preprocessing
    ↓
Resize / Normalize
    ↓
CNN Model
    ↓
Class Probabilities
    ↓
Confidence Check
    ↓
Supported Result
```

## Important Boundary

The CNN should produce a supported classification, not a medical
diagnosis.

Example:

``` text
Input:
Facial Image

Output:
Supported visual class
+
Confidence
```

If confidence is below a configured threshold:

``` text
Result:
Unable to classify confidently.

Action:
Complete the questionnaire or seek appropriate professional guidance.
```

------------------------------------------------------------------------

# 10. Random Forest Architecture

Random Forest can process structured user attributes.

## Example input

``` text
Skin Type
Hair Type
Scalp Type
Concern
Budget
Water Context
Other supported attributes
```

## Pipeline

``` text
User Attributes
      ↓
Feature Encoding
      ↓
Random Forest
      ↓
Predicted / Classified Category
```

The actual target variable must correspond to the dataset used during
training.

------------------------------------------------------------------------

# 11. Cosine Similarity Architecture

Cosine similarity is used for matching user attributes with product
attributes.

## Conceptual Flow

``` text
User Profile
     ↓
Feature Vector
     │
     │ cosine similarity
     ▼
Product Feature Vectors
     ↓
Similarity Scores
     ↓
Candidate Ranking
```

Example:

``` text
User:
Oily skin + acne-like concern

Product A:
Oily skin + acne + budget compatible

Product B:
Dry skin + moisturizing

Product C:
Oily skin + general care
```

The similarity layer compares supported product attributes rather than
making unsupported medical claims.

------------------------------------------------------------------------

# 12. Recommendation Engine Architecture

The recommendation engine combines multiple signals.

``` text
                     USER CONTEXT
                          │
        ┌─────────────────┼─────────────────┐
        │                 │                 │
     Profile           Budget         Environment
        │                 │                 │
        └─────────────────┼─────────────────┘
                          │
                          ▼
                  ML Classification
                          │
                          ▼
                  Candidate Products
                          │
                  ┌───────┴────────┐
                  ▼                ▼
             Constraints       Similarity
                  │                │
                  └───────┬────────┘
                          ▼
                    Final Ranking
                          │
                          ▼
                     Explanation
                          │
                          ▼
                   User Interface
```

------------------------------------------------------------------------

# 13. Recommendation Pipeline

``` text
1. Load user profile
2. Load assessment
3. Load supported environmental data
4. Load budget
5. Run relevant ML model
6. Retrieve candidate products
7. Filter unsupported/incompatible candidates
8. Calculate similarity
9. Apply budget constraint
10. Generate explanation
11. Store recommendation
12. Return result
```

------------------------------------------------------------------------

# 14. Recommendation Scoring

A future implementation can combine several normalized signals.

Conceptually:

``` text
Final Score =
    Profile Match
  + Concern Match
  + Product Attribute Similarity
  + Budget Compatibility
  + Environmental Relevance
  + User Preferences
```

The exact mathematical weighting should be determined experimentally.

The architecture should keep scoring logic in a dedicated service so
that the weights can be changed without modifying the UI.

------------------------------------------------------------------------

# 15. Budget Engine

The budget engine acts as a constraint layer.

``` text
User Budget
     ↓
Candidate Products
     ↓
Price Filter
     ↓
Eligible Products
```

Example:

``` text
Budget = ₹500

Product A = ₹399 → Eligible
Product B = ₹749 → Filtered
```

For:

``` text
Budget = ₹0
```

the system switches to:

``` text
Free / curated guidance mode
```

rather than blindly generating arbitrary remedies.

------------------------------------------------------------------------

# 16. Environmental Intelligence Layer

Environmental context is separated from the core recommendation
algorithm.

``` text
                 ENVIRONMENT ENGINE
                         │
        ┌────────────────┼────────────────┐
        │                │                │
      Water           Climate         Pollution
        │                │                │
        └────────────────┼────────────────┘
                         │
                       UV
                         │
                         ▼
                  Context Profile
```

## MVP

State-level water-quality information.

## Future

``` text
State
City
Water Hardness
TDS
Temperature
Humidity
Pollution
UV
Season
```

The system should retain the source and update timestamp for
environmental records.

------------------------------------------------------------------------

# 17. Ingredient Intelligence Architecture

``` text
Product
   ↓
Ingredient List
   ↓
Ingredient Database
   ↓
Ingredient Attributes
   ↓
User Concern
   ↓
Ingredient Matching
   ↓
Compatibility Explanation
```

The ingredient engine should be separate from the product recommendation
engine so it can later be reused by:

-   Product checker
-   Routine builder
-   Chatbot
-   Recommendation engine

------------------------------------------------------------------------

# 18. Product Compatibility Architecture

``` text
             PRODUCT CHECKER
                    │
        ┌───────────┼───────────┐
        ▼           ▼           ▼
     Product     User        Existing
   Ingredients   Profile      Routine
        │           │           │
        └───────────┼───────────┘
                    ▼
            Compatibility Engine
                    │
          ┌─────────┴─────────┐
          ▼                   ▼
       Matches             Conflicts/
                            Duplication
          │                   │
          └─────────┬─────────┘
                    ▼
                 Result
```

------------------------------------------------------------------------

# 19. Routine Builder Architecture

The routine engine transforms recommendations into an ordered care plan.

``` text
User Profile
     ↓
Concerns
     ↓
Recommended Products / Guidance
     ↓
Routine Rules
     ↓
Morning / Night / Weekly
     ↓
Routine
```

Example:

``` text
Morning
  1. Cleanser
  2. Moisturizer
  3. Sunscreen

Night
  1. Cleanser
  2. Supported treatment
  3. Moisturizer
```

The actual routine steps must come from the configured knowledge base
and supported product categories.

------------------------------------------------------------------------

# 20. Roadmap Architecture

The roadmap is a persistent journey state for the user.

``` text
Assessment
    ↓
Stage 1
    ↓
Stage 2
    ↓
Stage 3
    ↓
Review
    ↓
Reassessment
```

Each stage contains:

``` text
stage_id
task
start_date
end_date
status
completion
```

------------------------------------------------------------------------

# 21. Progress Architecture

Progress is stored independently from recommendations.

``` text
User
 │
 ├── Assessment
 ├── Routine
 ├── Roadmap
 └── Progress Entries
          │
          ├── Self Report
          ├── Adherence
          ├── Notes
          └── Optional Image
```

The progress engine can later compare multiple check-ins over time.

------------------------------------------------------------------------

# 22. Progress Feedback Loop

``` text
Recommendation
      ↓
Routine
      ↓
User Follows Routine
      ↓
Check-in
      ↓
Feedback
      ↓
Progress Analysis
      ↓
Updated Context
      ↓
Future Recommendation
```

This loop is one of the most important long-term architectural
components.

------------------------------------------------------------------------

# 23. Deal Intelligence Architecture

The deal engine should be independent of recommendations.

``` text
Recommendation
      ↓
Track Product
      ↓
Deal Watchlist
      ↓
Price / Deal Data
      ↓
Deal Detection
      ↓
Notification
```

## MVP

Use a curated database.

## Future

Use permitted external APIs or data integrations where available.

The core recommendation system should not depend on unstable website
scraping.

------------------------------------------------------------------------

# 24. Notification Architecture

``` text
                SCHEDULER
                    │
          ┌─────────┼─────────┐
          ▼         ▼         ▼
      Deal Job  Check-in Job  Roadmap Job
          │         │         │
          └─────────┼─────────┘
                    ▼
             Notification Service
                    │
                    ▼
                  Email
```

The notification service should accept a standardized message object:

``` text
recipient
subject
message
notification_type
priority
```

------------------------------------------------------------------------

# 25. APScheduler Architecture

APScheduler handles recurring background tasks in the college MVP.

Possible jobs:

``` text
Daily
 ├── Deal checks
 ├── Roadmap reminders
 └── Progress reminders
```

The scheduler should not contain business logic.

Instead:

``` text
Scheduler
   ↓
Service
   ↓
Database
   ↓
Notification
```

------------------------------------------------------------------------

# 26. Chatbot Architecture

The chatbot is a user interface to platform capabilities.

``` text
                    USER MESSAGE
                         │
                         ▼
                 Chatbot Controller
                         │
                         ▼
                 Intent / Request
                         │
       ┌─────────────────┼──────────────────┐
       ▼                 ▼                  ▼
   Profile Tool    Recommendation Tool   Progress Tool
       │                 │                  │
       └─────────────────┼──────────────────┘
                         ▼
                    Response Builder
                         │
                         ▼
                        USER
```

The chatbot should not bypass the underlying application services.

------------------------------------------------------------------------

# 27. Long-Term AI Agent Architecture

The future agent can act as an orchestrator.

``` text
                     AI AGENT
                        │
       ┌────────────────┼────────────────┐
       │                │                │
    Vision          Recommendation   Ingredient
     Tool                Tool           Tool
       │                │                │
      CNN             ML Engine      Knowledge DB
       │                │                │
       ├────────────────┼────────────────┤
       │                │                │
   Routine           Progress          Deal
    Tool              Tool             Tool
       │                │                │
       └────────────────┼────────────────┘
                        │
                        ▼
                  Response Builder
```

The agent should have access only to defined tools and validated data
sources.

------------------------------------------------------------------------

# 28. AI Agent Request Flow

Example:

``` text
User:
"My skin is getting dry and I moved to a new area."

                ↓

             AI Agent

                ↓

       ┌────────┴────────┐
       ▼                 ▼
Profile Tool       Environment Tool
       │                 │
       ▼                 ▼
Skin Profile       Water/Climate
       │                 │
       └────────┬────────┘
                ▼
        Recommendation Tool
                │
                ▼
          Routine Tool
                │
                ▼
             Response
```

This architecture allows the assistant to combine multiple sources
instead of relying on one model.

------------------------------------------------------------------------

# 29. Personal Care Intelligence Graph

The long-term system can be modeled as connected entities.

``` text
                       USER
                        │
        ┌───────────────┼────────────────┐
        │               │                │
       SKIN            HAIR             SCALP
        │               │                │
        └───────────────┼────────────────┘
                        │
                     CONCERNS
                        │
             ┌──────────┼──────────┐
             │          │          │
         PRODUCTS   INGREDIENTS  ROUTINES
             │          │          │
             └──────────┼──────────┘
                        │
                   ENVIRONMENT
                        │
             ┌──────────┼──────────┐
             │          │          │
           WATER     CLIMATE    POLLUTION
                        │
                        ▼
                     PROGRESS
                        │
                        ▼
                     FEEDBACK
                        │
                        ▼
                       USER
```

This is a conceptual architecture, not a requirement to implement a
graph database in the MVP.

------------------------------------------------------------------------

# 30. Database Architecture

MySQL is the primary persistent data store.

``` text
                     MYSQL
                       │
       ┌───────────────┼────────────────┐
       │               │                │
     USERS          PRODUCTS        INGREDIENTS
       │               │                │
       │               ├── PRODUCT_INGREDIENTS
       │               │
       ├── ASSESSMENTS │
       ├── ROUTINES    │
       ├── ROADMAPS    │
       ├── PROGRESS    │
       ├── FEEDBACK    │
       └── RECOMMENDATIONS
                       │
                 WATER_QUALITY
                       │
                    DEALS
```

------------------------------------------------------------------------

# 31. Database Relationships

``` text
USER
 │
 ├────< ASSESSMENT
 │
 ├────< RECOMMENDATION >──── PRODUCT
 │                             │
 │                             └────< PRODUCT_INGREDIENT >──── INGREDIENT
 │
 ├────< ROUTINE
 │          │
 │          └────< ROUTINE_STEP
 │
 ├────< ROADMAP
 │          │
 │          └────< PROGRESS
 │
 └────< FEEDBACK

PRODUCT ────< DEAL

LOCATION/STATE ──── WATER_QUALITY
```

`<` indicates a one-to-many relationship.

------------------------------------------------------------------------

# 32. Recommended Backend Project Structure

``` text
personal-care-ai/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
│
├── routes/
│   ├── auth_routes.py
│   ├── profile_routes.py
│   ├── assessment_routes.py
│   ├── image_routes.py
│   ├── recommendation_routes.py
│   ├── product_routes.py
│   ├── routine_routes.py
│   ├── roadmap_routes.py
│   ├── progress_routes.py
│   ├── deal_routes.py
│   └── chat_routes.py
│
├── services/
│   ├── profile_service.py
│   ├── assessment_service.py
│   ├── recommendation_service.py
│   ├── product_service.py
│   ├── ingredient_service.py
│   ├── environment_service.py
│   ├── routine_service.py
│   ├── roadmap_service.py
│   ├── progress_service.py
│   ├── deal_service.py
│   ├── notification_service.py
│   └── chat_service.py
│
├── ml/
│   ├── cnn/
│   │   ├── model.py
│   │   ├── preprocessing.py
│   │   └── inference.py
│   │
│   ├── random_forest/
│   │   ├── train.py
│   │   ├── preprocessing.py
│   │   └── inference.py
│   │
│   └── recommendation/
│       ├── similarity.py
│       ├── ranking.py
│       └── scoring.py
│
├── models/
│   ├── user.py
│   ├── product.py
│   ├── ingredient.py
│   ├── assessment.py
│   ├── recommendation.py
│   ├── routine.py
│   ├── roadmap.py
│   ├── progress.py
│   └── deal.py
│
├── jobs/
│   ├── scheduler.py
│   ├── deal_jobs.py
│   └── reminder_jobs.py
│
├── knowledge/
│   ├── personal_care_rules.json
│   ├── ingredients.json
│   └── home_care_guidance.json
│
├── data/
│   ├── products/
│   ├── water_quality/
│   └── datasets/
│
├── templates/
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── uploads/
│
└── tests/
    ├── test_auth.py
    ├── test_recommendations.py
    ├── test_products.py
    ├── test_routines.py
    └── test_progress.py
```

------------------------------------------------------------------------

# 33. Data Flow --- New User

``` text
User
 ↓
Register
 ↓
Login
 ↓
Profile Creation
 ↓
Assessment
 ↓
Optional Image
 ↓
CNN Analysis
 ↓
Structured User Context
 ↓
Recommendation Engine
 ↓
Product Recommendations
 ↓
Routine
 ↓
Roadmap
 ↓
Dashboard
```

------------------------------------------------------------------------

# 34. Data Flow --- Recommendation

``` text
User
 ↓
Request Recommendation
 ↓
Load Profile
 ↓
Load Assessment
 ↓
Load Environment
 ↓
Load Budget
 ↓
ML Classification
 ↓
Candidate Retrieval
 ↓
Filtering
 ↓
Cosine Similarity
 ↓
Ranking
 ↓
Explanation
 ↓
Store Recommendation
 ↓
Return to User
```

------------------------------------------------------------------------

# 35. Data Flow --- Image Analysis

``` text
Browser
 ↓
Image Upload
 ↓
Flask
 ↓
Validation
 ↓
Temporary/Protected Storage
 ↓
Preprocessing
 ↓
CNN
 ↓
Confidence Evaluation
 ↓
Analysis Record
 ↓
Recommendation Context
 ↓
User
```

------------------------------------------------------------------------

# 36. Data Flow --- Roadmap and Progress

``` text
Recommendation
 ↓
Routine
 ↓
Roadmap Generator
 ↓
Roadmap Stored
 ↓
Scheduled Reminder
 ↓
User Check-in
 ↓
Progress Record
 ↓
Progress Summary
 ↓
Updated User Context
```

------------------------------------------------------------------------

# 37. Data Flow --- Deal Alert

``` text
Tracked Product
      ↓
Deal Source / Curated Data
      ↓
Scheduler
      ↓
Price Comparison
      ↓
Deal Detected
      ↓
Notification Service
      ↓
Email
      ↓
User
```

------------------------------------------------------------------------

# 38. Security Architecture

## Authentication

Passwords must be stored using secure password hashing.

## Authorization

Users should only access their own:

-   Profile
-   Images
-   Recommendations
-   Routines
-   Roadmaps
-   Progress
-   Deal watchlists

## File Upload Security

Uploaded images should undergo:

-   File type validation
-   File size validation
-   Safe filename handling
-   Restricted storage
-   Access control

## Database Security

Use:

-   Parameterized queries / ORM
-   Environment variables for secrets
-   Least-privilege database credentials
-   No hard-coded passwords

------------------------------------------------------------------------

# 39. Privacy Architecture

Facial images are sensitive user data.

The system should therefore separate:

``` text
Image Storage
       +
Image Analysis
       +
User Record
```

Only required metadata should be stored.

Future production architecture should support:

``` text
Delete Image
Delete Account
Delete Progress
Delete Personal Data
```

The college MVP should avoid unnecessary collection of personal
information.

------------------------------------------------------------------------

# 40. Model Storage Architecture

Models should be stored separately from application code.

``` text
models/
│
├── cnn/
│   └── skin_model
│
├── random_forest/
│   └── recommendation_model
│
└── encoders/
    └── feature_encoders
```

The application should load trained models during startup or through a
model manager.

------------------------------------------------------------------------

# 41. Model Versioning

Each deployed model should have metadata:

``` text
model_name
model_version
training_date
dataset_version
supported_classes
evaluation_metrics
```

Example:

``` text
Skin CNN
Version: 1.0
Classes: [class1, class2, class3]
```

This becomes especially important when the project expands.

------------------------------------------------------------------------

# 42. Knowledge Base Architecture

Not every part of the platform should be generated by ML.

A curated knowledge layer should contain:

``` text
Personal Care Rules
Ingredient Information
Product Attributes
Supported Care Guidance
Safety Notes
```

Architecture:

``` text
AI Model
   +
Knowledge Base
   +
User Data
   +
Database
   ↓
Validated Recommendation
```

------------------------------------------------------------------------

# 43. Error Handling

The system should gracefully handle:

### Invalid image

``` text
"Please upload a supported image file."
```

### Low model confidence

``` text
"The image could not be classified confidently."
```

### Missing profile

``` text
"Complete your assessment to receive personalized recommendations."
```

### No product within budget

``` text
"No supported product was found within your selected budget."
```

### External data unavailable

``` text
"Current deal information is unavailable."
```

The application should log technical errors without exposing internal
details to users.

------------------------------------------------------------------------

# 44. Logging and Monitoring

The system should log:

``` text
API errors
Model inference errors
Scheduler failures
Email failures
Database errors
Authentication failures
```

Do not log sensitive information unnecessarily, especially raw facial
images or passwords.

------------------------------------------------------------------------

# 45. Testing Architecture

## Unit Tests

Test individual:

-   Services
-   Recommendation functions
-   Budget filtering
-   Similarity calculation
-   Roadmap generation
-   Progress calculations

## Integration Tests

Test:

``` text
Flask
+
MySQL
+
ML Service
```

## Model Tests

Evaluate:

``` text
CNN
Random Forest
Recommendation
```

## End-to-End Test

Example:

``` text
Register
 ↓
Assessment
 ↓
Recommendation
 ↓
Routine
 ↓
Roadmap
 ↓
Progress
```

------------------------------------------------------------------------

# 46. Deployment Architecture --- College MVP

A simple deployment can be:

``` text
             INTERNET
                 │
                 ▼
          Flask Web Server
                 │
        ┌────────┼─────────┐
        ▼        ▼         ▼
       ML      MySQL    Scheduler
        │        │         │
        └────────┼─────────┘
                 ▼
              Email
```

The exact hosting provider can be selected later.

------------------------------------------------------------------------

# 47. Long-Term Deployment Architecture

The architecture can evolve toward independently deployable services.

``` text
                    LOAD BALANCER
                          │
          ┌───────────────┼────────────────┐
          ▼               ▼                ▼
      Web/API          AI Service      Background
       Service                            Worker
          │               │                │
          └───────────────┼────────────────┘
                          ▼
                    Data Services
                          │
              ┌───────────┼───────────┐
              ▼           ▼           ▼
            MySQL       Object      Cache
                        Storage
```

This is a future architecture, not required for the college MVP.

------------------------------------------------------------------------

# 48. Scalability Strategy

The system should scale in stages.

## Stage 1

``` text
Single Flask Application
+
MySQL
+
Local/hosted ML models
+
APScheduler
```

## Stage 2

``` text
Flask
+
Separate ML service
+
Background worker
+
Object storage
```

## Stage 3

``` text
API
+
AI/Agent Service
+
Recommendation Service
+
Product Service
+
Notification Service
+
Database
+
Cache
```

The codebase should therefore avoid assumptions that every component
must remain inside one Flask file.

------------------------------------------------------------------------

# 49. Architecture by Product Stage

  Component                    MVP        Advanced       Long-Term
  ---------------------------- ---------- -------------- -----------
  Flask                        ✓          ✓              API layer
  MySQL                        ✓          ✓              ✓
  Random Forest                ✓          ✓              ✓
  CNN                          ✓          ✓              ✓
  Cosine Similarity            ✓          ✓              ✓
  Water Context                ✓          ✓              ✓
  Ingredient Engine            Optional   ✓              ✓
  Product Checker              Optional   ✓              ✓
  Routine Engine               ✓          ✓              ✓
  Roadmap                      ✓          ✓              ✓
  Progress                     ✓          ✓              ✓
  Deal Engine                  ✓          ✓              ✓
  Chatbot                      Optional   ✓              ✓
  Agent                        ---        Experimental   ✓
  Body Care                    ---        ✓              ✓
  Oral Care                    ---        ---            ✓
  Fragrance                    ---        ---            ✓
  Environmental Intelligence   Basic      Expanded       Full

------------------------------------------------------------------------

# 50. Recommended Implementation Order

The architecture should be implemented in this order:

``` text
1. Project Structure
       ↓
2. MySQL Database
       ↓
3. User Authentication
       ↓
4. User Profile
       ↓
5. Assessment
       ↓
6. Product Dataset
       ↓
7. Random Forest
       ↓
8. Cosine Similarity
       ↓
9. Recommendation Service
       ↓
10. Water Context
       ↓
11. CNN
       ↓
12. Routine Builder
       ↓
13. Roadmap
       ↓
14. Progress
       ↓
15. Deal System
       ↓
16. Email Notifications
       ↓
17. Chatbot
       ↓
18. Ingredient Intelligence
       ↓
19. Product Compatibility
       ↓
20. Agent Architecture
```

------------------------------------------------------------------------

# 51. Architecture Decision Summary

  -----------------------------------------------------------------------
  Decision                Choice                  Reason
  ----------------------- ----------------------- -----------------------
  Frontend                HTML/CSS/JS/Bootstrap   Simple and suitable for
                                                  MVP

  Backend                 Flask                   Lightweight Python
                                                  backend

  Database                MySQL                   Structured relational
                                                  data

  Structured ML           Random Forest           Suitable for tabular
                                                  attributes

  Similarity              Cosine Similarity       Product/profile
                                                  matching

  Image ML                CNN                     Image classification

  Data Processing         Pandas/NumPy            ML preprocessing

  Scheduler               APScheduler             Background jobs

  Email                   Flask-Mail/SMTP         Notifications

  Architecture            Layered + Modular       Maintainability and
                                                  future expansion

  Agent                   Tool-based              Keeps AI capabilities
                          orchestration           controlled

  Long-term domains       Modular                 Allows Skin → Hair →
                                                  Body → Oral etc.
  -----------------------------------------------------------------------

------------------------------------------------------------------------

# 52. Final Architecture Vision

The architecture is designed around one central idea:

``` text
                 USER
                  │
                  ▼
            PERSONAL PROFILE
                  │
        ┌─────────┼─────────┐
        ▼         ▼         ▼
      INPUT     IMAGE    ENVIRONMENT
        │        CNN          │
        └─────────┼───────────┘
                  ▼
           AI / ML ENGINE
                  │
        ┌─────────┼──────────┐
        ▼         ▼          ▼
  RECOMMEND    ROUTINE    PRODUCT
    ENGINE      ENGINE     ENGINE
        │         │          │
        └─────────┼──────────┘
                  ▼
              ROADMAP
                  │
                  ▼
              PROGRESS
                  │
                  ▼
              FEEDBACK
                  │
                  └───────────────┐
                                  │
                                  ▼
                             USER CONTEXT
                                  │
                                  └──────→ AI AGENT
```

The college implementation should remain a manageable monolithic Flask
application with clearly separated modules.

The long-term architecture can evolve into a service-oriented AI
platform without replacing the fundamental data flow.

The core architectural loop is:

> **Assess → Analyze → Recommend → Plan → Track → Learn → Reassess**

That loop is the foundation of the Personal Care Intelligence Platform.
