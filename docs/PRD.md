# PRD --- Personal Care Intelligence Platform

**Document Version:** 2.0\
**Project Stage:** College Mini Project → Long-Term Product Vision\
**Product Type:** AI/ML Web-Based Personal Care Platform\
**Primary MVP Platform:** Web\
**Backend:** Flask\
**Database:** MySQL\
**Machine Learning:** Scikit-learn + CNN-based image analysis\
**Frontend:** HTML, CSS, JavaScript, Bootstrap

------------------------------------------------------------------------

# 1. Executive Summary

## 1.1 Product Name

**Personal Care Intelligence Platform**

Working project title:

**AI-Based Overall Personal Care Recommendation System**

## 1.2 Product Vision

The Personal Care Intelligence Platform is designed to evolve from a
college mini-project recommendation system into a broader AI-assisted
personal-care ecosystem.

The platform will help users:

> **Understand → Assess → Recommend → Plan → Follow → Track → Improve**

Instead of treating personal care as a single product recommendation
problem, the platform will consider multiple connected areas of a user's
personal-care journey:

-   Skin care
-   Hair care
-   Scalp care
-   Body care
-   Oral care
-   Fragrance
-   Lifestyle context
-   Environmental factors
-   Products
-   Ingredients
-   Routines
-   Progress
-   Budget
-   Deals

The initial college implementation will focus on a realistic and
testable subset of this vision. The larger architecture will remain
modular so that additional personal-care domains can be added after the
college project.

------------------------------------------------------------------------

# 2. Product Philosophy

The platform should not simply answer:

> "What product should I buy?"

It should answer:

> "What personal-care approach is appropriate for my current needs,
> circumstances, budget, and goals, and how can I track it over time?"

This creates a continuous user journey:

``` text
Understand Me
      ↓
Assess Me
      ↓
Identify Concerns
      ↓
Build My Routine
      ↓
Recommend Products
      ↓
Explain Recommendations
      ↓
Track My Progress
      ↓
Adjust My Routine
      ↓
Notify Me
```

------------------------------------------------------------------------

# 3. Problem Statement

Users often struggle with personal-care decisions because their
requirements differ according to:

-   Skin type
-   Hair type
-   Scalp condition
-   Personal concerns
-   Budget
-   Lifestyle
-   Environment
-   Water quality
-   Existing routine
-   Existing products
-   Ingredient preferences

A generic product recommendation may not account for these interacting
factors.

The project therefore aims to create a personalized system that combines
structured user information, optional image analysis, product
information, environmental context, recommendation algorithms, and
continuous progress tracking.

The original project documentation identifies personalized deal/sale
alerts and state-wise water-quality information as important
differentiating features. This PRD extends that foundation into a
broader personal-care intelligence platform.

------------------------------------------------------------------------

# 4. Product Vision

## 4.1 Long-Term Vision

``` text
                    PERSONAL CARE AI
                           │
       ┌───────────────────┼────────────────────┐
       │                   │                    │
     BODY                 MIND                ENVIRONMENT
       │                   │                    │
       └───────────────────┼────────────────────┘
                           │
                    PERSONAL PROFILE
                           │
        ┌──────────────────┼──────────────────┐
        │                  │                  │
       SKIN              HAIR               SCALP
        │                  │                  │
        └──────────────────┼──────────────────┘
                           │
        ┌──────────────────┼──────────────────┐
        │                  │                  │
      ORAL             FRAGRANCE          LIFESTYLE
        │                  │                  │
        └──────────────────┼──────────────────┘
                           │
                    PRODUCT / INGREDIENT
                        INTELLIGENCE
                           │
                       ROUTINES
                           │
                       PROGRESS
                           │
                      AI ASSISTANT
```

------------------------------------------------------------------------

# 5. Personal Care Domains

The long-term system is intended to support multiple personal-care
domains.

## 5.1 Skin Care

Potential areas:

-   Skin type
-   Acne-like concerns
-   Dryness
-   Oiliness
-   Redness
-   Dark spots
-   Uneven appearance
-   Other supported dataset classes

## 5.2 Hair Care

Potential areas:

-   Hair type
-   Dry hair
-   Oily hair
-   Frizz
-   Hair-fall-related concerns
-   Hair damage
-   Hair-care routine

## 5.3 Scalp Care

Potential areas:

-   Dry scalp
-   Oily scalp
-   Dandruff-related concerns
-   Scalp sensitivity
-   Scalp-care routine

## 5.4 Body Care

Future areas:

-   Body wash
-   Body moisturization
-   Body-care routine
-   Dryness-related concerns
-   Product recommendations

## 5.5 Oral Care

Future areas:

-   Toothpaste
-   Mouthwash
-   Oral-care routines
-   Sensitivity-related product categories

This area should remain informational and should not be treated as
dental diagnosis.

## 5.6 Fragrance

Future areas:

-   Perfumes
-   Deodorants
-   Fragrance preferences
-   Occasion-based suggestions
-   Seasonal suggestions

## 5.7 Lifestyle Context

Potential contextual factors:

-   Sleep
-   Hydration
-   Exercise
-   Diet-related context
-   Stress/self-reported lifestyle factors
-   Routine consistency

These factors should be treated as context rather than as diagnostic
inputs.

------------------------------------------------------------------------

# 6. Environmental Intelligence

Personal care can be influenced by the user's environment.

The platform may eventually consider:

``` text
ENVIRONMENT
│
├── Water Hardness
├── TDS
├── Climate
├── Humidity
├── Temperature
├── Pollution
├── UV Exposure
└── Season
```

## 6.1 Water Quality

The college MVP will use state-level water-quality information as an
estimated regional context.

Example:

``` text
State
  ↓
Estimated Water Hardness
  ↓
Recommendation Context
```

The system must not represent state-level data as the exact water
quality of a user's home.

## 6.2 Future Environmental Expansion

The long-term system may support:

``` text
State
+
City
+
Optional TDS/Hardness
+
Climate
+
Humidity
+
Pollution
+
UV
```

This creates an environmental context engine.

------------------------------------------------------------------------

# 7. Target Users

## Primary User

People looking for personalized guidance for:

-   Skin
-   Hair
-   Scalp
-   Body care
-   Oral care
-   Fragrance
-   Product selection
-   Routine building
-   Progress tracking

## Example User

``` text
Skin: Oily
Concern: Acne-like
Hair: Dry
Scalp: Normal
State: Karnataka
Budget: ₹500
```

The user may optionally upload an image.

The system then combines the available information to create a
personalized recommendation and care roadmap.

------------------------------------------------------------------------

# 8. Core Product Journey

``` text
                    USER
                     │
                     ▼
                Assessment
                     │
             ┌───────┴────────┐
             │                │
       Questionnaire        Image
             │                │
             │               CNN
             │                │
             └───────┬────────┘
                     │
              Personal Profile
                     │
          ┌──────────┼──────────┐
          │          │          │
       Concerns    Budget    Environment
          │          │          │
          └──────────┼──────────┘
                     │
             AI Analysis Layer
                     │
             Recommendation
                     │
             Routine Builder
                     │
                Roadmap
                     │
             Progress Tracking
                     │
          ┌──────────┴──────────┐
          │                     │
      Deal Alerts          Check-ins
```

------------------------------------------------------------------------

# 9. Product Modules

The complete platform is divided into the following modules:

1.  User Profile
2.  Personal-Care Assessment
3.  Image Analysis
4.  Concern Classification
5.  Recommendation Engine
6.  Ingredient Intelligence
7.  Product Compatibility
8.  Budget Engine
9.  Environmental Intelligence
10. Routine Builder
11. Personal Roadmap
12. Progress Tracking
13. Feedback Engine
14. Deal Tracking
15. Notification System
16. Conversational Assistant
17. Long-Term AI Agent
18. Analytics and Administration

------------------------------------------------------------------------

# 10. User Profile Module

The platform shall maintain a user profile containing relevant
information.

## Profile Fields

-   User ID
-   Name
-   Email
-   Age
-   Optional demographic information required by the final model
-   State
-   Skin type
-   Hair type
-   Scalp condition
-   Personal-care concerns
-   Budget
-   Lifestyle preferences
-   Notification preferences

The profile should be editable.

------------------------------------------------------------------------

# 11. Assessment Module

The assessment module shall collect structured information.

## Skin

-   Oily
-   Dry
-   Combination
-   Normal
-   Sensitive

## Hair

-   Dry
-   Oily
-   Normal
-   Curly
-   Straight
-   Wavy

## Scalp

-   Dry
-   Oily
-   Dandruff-related
-   Sensitive
-   Normal

## Concerns

The available concerns must match the supported datasets and trained
models.

The system should not advertise classes that the underlying model cannot
actually identify.

------------------------------------------------------------------------

# 12. Image Intelligence Module

The system shall support optional image-based analysis.

## Pipeline

``` text
Image Upload
     ↓
Validation
     ↓
Preprocessing
     ↓
CNN
     ↓
Supported Classification
     ↓
Confidence
     ↓
Recommendation Engine
```

The CNN should be treated as an AI-assisted visual classification
component.

It should not be represented as a medical diagnosis system.

## Image Analysis Output

Example:

``` text
Possible visible concern:
Acne-like concern

Confidence:
87%

Next step:
Complete your personal-care assessment.
```

------------------------------------------------------------------------

# 13. Multimodal Intelligence

The platform should combine:

``` text
QUESTIONNAIRE
      +
IMAGE ANALYSIS
      +
USER PROFILE
      +
ENVIRONMENT
      +
BUDGET
      +
EXISTING ROUTINE
```

into a unified user context.

This is an important distinction from a system that relies only on an
image classifier.

------------------------------------------------------------------------

# 14. Recommendation Engine

The recommendation engine will combine machine-learning and rule-based
components.

## Planned components

### Random Forest

Used for supported classification/prediction tasks.

### Cosine Similarity

Used to compare user attributes with product attributes and rank
compatible products.

### Rule/Constraint Layer

Used for:

-   Budget
-   Availability
-   Supported concern
-   Product category
-   User preferences
-   Environmental context

## Pipeline

``` text
User Context
     ↓
Random Forest
     ↓
Relevant Product Categories
     ↓
Candidate Filtering
     ↓
Cosine Similarity
     ↓
Ranking
     ↓
Explanation
     ↓
Recommendations
```

------------------------------------------------------------------------

# 15. Recommendation Compatibility Score

The long-term system may produce a recommendation compatibility score.

Example:

``` text
Product A
Compatibility: High

Product B
Compatibility: Medium

Product C
Compatibility: Lower
```

The score should describe compatibility with the system's modeled
attributes.

It must not be represented as a medical probability or guarantee of
effectiveness.

------------------------------------------------------------------------

# 16. Recommendation Explanation Engine

Each recommendation should explain relevant factors.

Example:

``` text
Why this was recommended:

✓ Matches selected skin type
✓ Relevant to selected concern
✓ Within selected budget
✓ Matches available product attributes
✓ Environmental context considered
```

The explanation must reflect actual features used by the recommendation
pipeline.

------------------------------------------------------------------------

# 17. Ingredient Intelligence

A long-term feature will allow the platform to understand products at
ingredient level.

## Architecture

``` text
User Concern
      ↓
Desired / Relevant Ingredient Profile
      ↓
Product Ingredients
      ↓
Ingredient Matching
      ↓
Compatibility Analysis
```

Example:

``` text
Concern
  ↓
Ingredient Profile
  ↓
Product Comparison
```

The system should distinguish between:

-   Ingredient presence
-   Ingredient relevance
-   Product compatibility

It should not automatically imply that an ingredient guarantees
treatment.

------------------------------------------------------------------------

# 18. Product Compatibility Checker

The user should eventually be able to ask:

> "Is this product suitable for me?"

## Input

-   Product name
-   Product information
-   Product image or ingredient list, where supported

## Analysis

``` text
Product
   +
Ingredients
   +
User Profile
   +
Current Routine
   +
Budget
```

## Output

``` text
Compatibility Analysis

Skin match: ✓
Concern match: ✓
Budget: ✓
Routine duplication: Possible
```

The system should explain the reasons.

------------------------------------------------------------------------

# 19. Existing Routine Awareness

The long-term platform should know what the user is already using.

Example:

``` text
Current Routine
│
├── Cleanser
├── Moisturizer
└── Sunscreen
```

When evaluating a new product:

``` text
New Product
     ↓
Current Routine
     ↓
Ingredient / Category Comparison
     ↓
Potential Duplication
     ↓
Compatibility
```

This helps the platform answer:

> "Do I actually need this product?"

------------------------------------------------------------------------

# 20. Budget Intelligence

The budget engine shall influence recommendations.

## Example Budget Levels

``` text
₹0
₹1–₹500
₹501–₹1000
₹1000+
```

## Zero-Budget Mode

A zero budget should not automatically mean that the system can generate
arbitrary home remedies.

Instead it should provide:

-   Free routine guidance
-   Lifestyle/context guidance
-   Curated low-risk care information
-   Existing household-care options where supported
-   Educational information

Home-care recommendations should come from a curated knowledge base.

------------------------------------------------------------------------

# 21. Routine Builder

The system should eventually create routines rather than only product
lists.

## Routine Structure

``` text
MORNING
  ↓
Step 1
Step 2
Step 3

NIGHT
  ↓
Step 1
Step 2
Step 3

WEEKLY
  ↓
Task
```

The routine should be generated from the user's profile and selected
goals.

------------------------------------------------------------------------

# 22. Personal Care Roadmap

The roadmap converts recommendations into a journey.

Example:

``` text
DAY 0
Assessment

WEEK 1
Start routine

WEEK 2
Consistency check

WEEK 3
Progress check

WEEK 4
Optional image update

WEEK 6
Review
```

Each stage may contain:

-   Task
-   Date
-   Status
-   Reminder
-   Feedback
-   Notes

------------------------------------------------------------------------

# 23. Progress Tracking

Users can record:

-   Better
-   Same
-   Worse
-   Routine adherence
-   New concerns
-   Notes
-   Optional image
-   Personal observations

## Progress Timeline

``` text
Assessment
     ↓
Week 2
     ↓
Week 4
     ↓
Week 6
```

The platform should not treat CNN confidence changes as clinical
improvement percentages.

Progress should combine multiple signals where available.

------------------------------------------------------------------------

# 24. Progress Intelligence

The long-term system may combine:

``` text
Self Report
+
Routine Adherence
+
Follow-up Assessment
+
Optional Image Analysis
+
User Feedback
```

to generate a progress summary.

Example:

> "Your latest check-in indicates that you feel your skin has improved.
> Your routine adherence was 82% this period."

The system should clearly distinguish self-reported information from
model-generated observations.

------------------------------------------------------------------------

# 25. Deal Intelligence

The platform should eventually function as a personalized deal
assistant.

## Flow

``` text
Recommended Product
      ↓
Track Product
      ↓
Monitor Price/Deal Data
      ↓
Deal Detected
      ↓
Notify User
```

## College MVP

Use a manually curated deal table.

## Future

Use legitimate product/affiliate APIs where available.

The project should not depend on unstable scraping for the core academic
demonstration.

------------------------------------------------------------------------

# 26. Notification System

Notifications may include:

### Deal Notification

``` text
A tracked product has a new deal.

Previous: ₹499
Current: ₹349
```

### Roadmap Notification

``` text
Your Week 3 personal-care check-in is ready.
```

### Progress Reminder

``` text
It's time to update your progress.
```

The initial system may use email.

------------------------------------------------------------------------

# 27. Conversational Personal Care Assistant

The chatbot should act as the conversational interface to the platform.

Example:

``` text
User:
"I have oily skin and acne-like concerns."

Assistant:
"Let's assess your current routine and budget."

       ↓

Profile Tool

       ↓

User:
"My budget is ₹500."

       ↓

Recommendation Tool

       ↓

Assistant:
"Here are the supported options and why they match
your profile."
```

The chatbot should use actual project modules rather than inventing
recommendations independently.

------------------------------------------------------------------------

# 28. Long-Term AI Agent

The future system may introduce an agentic layer.

``` text
                 PERSONAL CARE AGENT
                         │
       ┌─────────────────┼─────────────────┐
       │                 │                 │
   Vision Tool      Recommendation      Routine Tool
       │                 │                 │
      CNN             ML Engine        Roadmap
       │                 │                 │
       ├─────────────────┼─────────────────┤
       │                 │                 │
 Ingredient Tool    Progress Tool      Deal Tool
       │                 │                 │
       └─────────────────┼─────────────────┘
                         │
                    User Response
```

The agent would decide which internal capability is required for a
user's request.

The agent should orchestrate validated tools/models rather than become
an unrestricted source of personal-care claims.

------------------------------------------------------------------------

# 29. Personal Care Intelligence Graph

The long-term platform should connect personal-care entities instead of
treating them as isolated features.

``` text
                         USER
                          │
          ┌───────────────┼────────────────┐
          │               │                │
        SKIN             HAIR             SCALP
          │               │                │
          └───────────────┼────────────────┘
                          │
                  PERSONAL CONCERNS
                          │
          ┌───────────────┼────────────────┐
          │               │                │
       PRODUCTS       INGREDIENTS       ROUTINES
          │               │                │
          └───────────────┼────────────────┘
                          │
                    ENVIRONMENT
                          │
          ┌───────────────┼────────────────┐
          │               │                │
        WATER          CLIMATE          POLLUTION
                          │
                          ↓
                       PROGRESS
                          │
                          ↓
                    AI ASSISTANT
```

This graph is the long-term conceptual foundation of the platform.

------------------------------------------------------------------------

# 30. Database Architecture

## USERS

``` text
user_id
name
email
age
state
skin_type
hair_type
scalp_condition
budget
notification_preference
created_at
```

## PRODUCTS

``` text
product_id
name
brand
category
price
description
source
url
availability
```

## PRODUCT_ATTRIBUTES

``` text
product_id
attribute
value
```

## INGREDIENTS

``` text
ingredient_id
name
description
```

## PRODUCT_INGREDIENTS

``` text
product_id
ingredient_id
```

## WATER_QUALITY

``` text
water_id
state
hardness_category
tds_min
tds_max
source
last_updated
notes
```

## ENVIRONMENT

Future table:

``` text
environment_id
location
temperature
humidity
pollution
uv_index
season
timestamp
source
```

## RECOMMENDATIONS

``` text
recommendation_id
user_id
product_id
score
reason
created_at
```

## ROUTINES

``` text
routine_id
user_id
name
domain
created_at
```

## ROUTINE_STEPS

``` text
step_id
routine_id
product_id
step_order
time_of_day
frequency
```

## ROADMAPS

``` text
roadmap_id
user_id
stage
task
start_date
end_date
status
```

## PROGRESS

``` text
progress_id
user_id
roadmap_id
date
self_report
adherence
notes
image_reference
```

## DEALS

``` text
deal_id
product_id
platform
old_price
new_price
discount
valid_from
valid_until
source_url
```

## FEEDBACK

``` text
feedback_id
user_id
recommendation_id
rating
comment
created_at
```

------------------------------------------------------------------------

# 31. System Architecture

``` text
┌──────────────────────────────────────────────────────────────┐
│                         USER LAYER                           │
│                                                              │
│ Questionnaire │ Image │ Chatbot │ Product Checker │ Dashboard│
└──────────────────────────────┬───────────────────────────────┘
                               │
                               ▼
┌──────────────────────────────────────────────────────────────┐
│                     FLASK APPLICATION                        │
│                                                              │
│ Routes │ APIs │ Authentication │ Sessions │ Scheduler        │
└──────────────────────────────┬───────────────────────────────┘
                               │
                               ▼
┌──────────────────────────────────────────────────────────────┐
│                    PERSONAL CARE AI LAYER                    │
│                                                              │
│ CNN │ Random Forest │ Cosine Similarity │ Rules │ Agent      │
└──────────────────────────────┬───────────────────────────────┘
                               │
                               ▼
┌──────────────────────────────────────────────────────────────┐
│                  INTELLIGENCE / CONTEXT LAYER                │
│                                                              │
│ User │ Concerns │ Budget │ Ingredients │ Environment         │
│ Products │ Existing Routine │ Water │ Progress               │
└──────────────────────────────┬───────────────────────────────┘
                               │
                               ▼
┌──────────────────────────────────────────────────────────────┐
│                       MYSQL DATABASE                         │
│                                                              │
│ Users │ Products │ Ingredients │ Water │ Deals │ Routines    │
│ Recommendations │ Roadmaps │ Progress │ Feedback             │
└──────────────────────────────┬───────────────────────────────┘
                               │
                               ▼
┌──────────────────────────────────────────────────────────────┐
│                    ENGAGEMENT LAYER                          │
│                                                              │
│ Roadmap │ Check-ins │ Progress │ Deals │ Email Notifications │
└──────────────────────────────────────────────────────────────┘
```

------------------------------------------------------------------------

# 32. Technology Stack

  Layer              Technology
  ------------------ ----------------------------------------
  Programming        Python
  Frontend           HTML, CSS, JavaScript, Bootstrap
  Backend            Flask
  Machine Learning   Scikit-learn
  Image Analysis     CNN / selected deep-learning framework
  Data Processing    Pandas, NumPy
  Database           MySQL
  Recommendation     Random Forest + Cosine Similarity
  Scheduling         APScheduler
  Email              Flask-Mail / SMTP
  Development        VS Code, Jupyter Notebook
  Version Control    Git / GitHub

------------------------------------------------------------------------

# 33. MVP --- College Version

The college project should not attempt to implement the entire long-term
platform.

## Must Have

``` text
User Profile
Questionnaire
Product Dataset
MySQL
Random Forest
Cosine Similarity
Budget Filtering
State Water Context
Recommendation Explanation
Flask Frontend/Backend
```

## Strongly Recommended

``` text
CNN Image Module
Personal Roadmap
Progress Check-ins
Manual Deal Dataset
Email Notification
```

## Optional

``` text
Basic Chatbot
Ingredient Comparison
Product Compatibility Checker
```

------------------------------------------------------------------------

# 34. Phase 2 --- Advanced Platform

After the MVP:

``` text
CNN improvement
+
Ingredient Intelligence
+
Product Compatibility
+
Existing Routine Awareness
+
Better Roadmaps
+
Progress Intelligence
+
Environmental Context
```

------------------------------------------------------------------------

# 35. Phase 3 --- Personal Care Ecosystem

Expand from:

``` text
Skin
Hair
Scalp
```

to:

``` text
Skin
Hair
Scalp
Body
Oral
Fragrance
Lifestyle
Environment
```

Each domain should use a common platform architecture.

------------------------------------------------------------------------

# 36. Phase 4 --- Intelligent Personal Care Assistant

Introduce:

``` text
Conversational AI
+
Tool Calling
+
Personal Profile
+
Recommendation Engine
+
Routine Engine
+
Progress Engine
+
Deal Engine
```

The user should eventually be able to communicate naturally:

> "My skin has been getting drier recently. I also moved to a place with
> harder water. What should I change in my routine?"

The assistant would use the relevant internal modules to construct a
response.

------------------------------------------------------------------------

# 37. Phase 5 --- Long-Term Product

The long-term platform could become:

``` text
                 PERSONAL CARE ECOSYSTEM
                           │
       ┌───────────────────┼────────────────────┐
       │                   │                    │
  CARE INTELLIGENCE   PRODUCT INTELLIGENCE   PROGRESS
       │                   │                    │
       ├── Skin            ├── Products         ├── Roadmap
       ├── Hair            ├── Ingredients      ├── Check-ins
       ├── Scalp           ├── Compatibility    ├── History
       ├── Body            └── Deals            └── Feedback
       ├── Oral
       └── Fragrance
                           │
                    ENVIRONMENT
                           │
              Water │ Climate │ Pollution
                           │
                           ▼
                     AI ASSISTANT
```

------------------------------------------------------------------------

# 38. Safety and Trust

The system must clearly distinguish between:

-   AI-assisted classification
-   Product recommendation
-   Lifestyle/contextual guidance
-   Medical diagnosis

The system must not claim to diagnose diseases.

It must not claim that a product will cure a condition.

It must not generate arbitrary home remedies without a curated knowledge
base.

It should provide a low-confidence/uncertain state when model output is
unreliable.

Users should be encouraged to seek appropriate professional advice for
persistent, severe, or concerning issues.

------------------------------------------------------------------------

# 39. Privacy

The system should:

-   Minimize personal information collection.
-   Hash passwords securely.
-   Restrict user data access.
-   Protect facial images.
-   Avoid public exposure of uploaded images.
-   Provide data deletion capabilities in production.
-   Clearly communicate how images and personal data are used.

------------------------------------------------------------------------

# 40. Explainability

The platform should explain:

``` text
Why was this concern detected?
Why was this product recommended?
Why was this product filtered?
How did budget affect the recommendation?
How did environment affect the recommendation?
Why is this routine being suggested?
```

The system should distinguish:

``` text
Model output
vs.
Rule-based decision
vs.
User-provided information
vs.
Curated knowledge
```

------------------------------------------------------------------------

# 41. Success Criteria

The college MVP is successful when a user can:

1.  Create a profile.
2.  Complete an assessment.
3.  Enter skin/hair/scalp information.
4.  Enter budget.
5.  Select a state.
6.  Receive water-quality context.
7.  Optionally upload an image.
8.  Receive supported CNN analysis.
9.  Receive personalized recommendations.
10. Understand why recommendations were generated.
11. Start a roadmap.
12. Complete a progress check-in.
13. Track a product deal where deal data is available.
14. Receive an email notification.

The long-term platform succeeds when the same architecture can support
multiple personal-care domains and maintain a continuous user journey.

------------------------------------------------------------------------

# 42. ML Evaluation

## Random Forest

Evaluate using appropriate available labels:

-   Accuracy
-   Precision
-   Recall
-   F1-score
-   Confusion matrix

## CNN

Evaluate using:

-   Accuracy
-   Precision
-   Recall
-   F1-score
-   Confusion matrix
-   Validation performance
-   Test performance

## Recommendation System

Evaluate:

-   Top-K relevance
-   Recommendation consistency
-   Budget compliance
-   User feedback
-   Coverage of supported product categories

Metrics should be reported from actual experiments rather than
predetermined.

------------------------------------------------------------------------

# 43. Risks

  -----------------------------------------------------------------------
  Risk                    Impact                  Mitigation
  ----------------------- ----------------------- -----------------------
  Scope becomes too large High                    Separate MVP and future
                                                  roadmap

  Small CNN dataset       High                    Limit classes and
                                                  evaluate carefully

  Poor image quality      High                    Validation and
                                                  confidence handling

  Incorrect product data  High                    Curate and validate
                                                  datasets

  State-level water data  Medium                  Present as regional
  too broad                                       estimate

  Web scraping            High                    Curated deal dataset
  instability                                     for MVP

  Hallucinated home       High                    Curated knowledge base
  remedies                                        

  Recommendation bias     Medium                  Test across multiple
                                                  user profiles

  Privacy issues with     High                    Secure storage and
  facial images                                   access control

  Too many personal-care  Medium                  Build a reusable domain
  domains                                         architecture

  Overreliance on chatbot Medium                  Keep actual
                                                  intelligence in
                                                  dedicated modules
  -----------------------------------------------------------------------

------------------------------------------------------------------------

# 44. Development Roadmap

## Phase 1 --- Foundation

``` text
Requirements
↓
Datasets
↓
Database
↓
Flask structure
↓
Frontend
```

## Phase 2 --- Recommendation Intelligence

``` text
Preprocessing
↓
Feature Engineering
↓
Random Forest
↓
Cosine Similarity
↓
Budget Filtering
↓
Explanation
```

## Phase 3 --- Environmental Context

``` text
State Data
↓
Water Hardness
↓
Recommendation Integration
```

## Phase 4 --- Visual Intelligence

``` text
Image Dataset
↓
Preprocessing
↓
CNN
↓
Evaluation
↓
Flask Integration
```

## Phase 5 --- Personalization

``` text
Routine
↓
Roadmap
↓
Progress
↓
Feedback
```

## Phase 6 --- Engagement

``` text
Deals
↓
Scheduler
↓
Email
```

## Phase 7 --- Intelligence Expansion

``` text
Ingredients
↓
Product Compatibility
↓
Existing Routine
↓
Environmental Intelligence
```

## Phase 8 --- AI Assistant

``` text
Chatbot
↓
Tool Orchestration
↓
Personal Care Agent
```

------------------------------------------------------------------------

# 45. Future Feature Matrix

  Feature                   College MVP   Advanced   Long-Term
  ----------------------- ------------- ---------- -----------
  Skin                                ✓          ✓           ✓
  Hair                                ✓          ✓           ✓
  Scalp                               ✓          ✓           ✓
  Body                              ---          ✓           ✓
  Oral                              ---        ---           ✓
  Fragrance                         ---        ---           ✓
  Questionnaire                       ✓          ✓           ✓
  CNN                       Recommended          ✓           ✓
  Random Forest                       ✓          ✓           ✓
  Cosine Similarity                   ✓          ✓           ✓
  Water Quality                       ✓          ✓           ✓
  Climate                           ---          ✓           ✓
  Pollution                         ---          ✓           ✓
  UV                                ---          ✓           ✓
  Ingredients                  Optional          ✓           ✓
  Product Compatibility        Optional          ✓           ✓
  Routine Builder           Recommended          ✓           ✓
  Roadmap                   Recommended          ✓           ✓
  Progress                  Recommended          ✓           ✓
  Deal Alerts               Recommended          ✓           ✓
  Chatbot                      Optional          ✓           ✓
  AI Agent                          ---     Future           ✓

------------------------------------------------------------------------

# 46. Example Full User Experience

## Step 1 --- User enters the platform

``` text
Welcome to Personal Care AI

What would you like help with?

[ Skin ]
[ Hair ]
[ Scalp ]
[ Body ]
[ Oral ]
[ Fragrance ]
[ Full Assessment ]
```

## Step 2 --- User chooses Full Assessment

``` text
Skin Type
Hair Type
Scalp
Concerns
Lifestyle
Budget
Location
```

## Step 3 --- Optional image

``` text
Upload a facial image
```

## Step 4 --- AI analysis

``` text
Questionnaire
+
CNN
+
Environment
+
Budget
```

## Step 5 --- Personal Care Profile

``` text
YOUR PROFILE

Skin: Oily
Concern: Acne-like
Hair: Dry
Scalp: Normal
Water Context: Hard
Budget: ₹500
```

## Step 6 --- Recommendations

``` text
Recommended Products
+
Free/low-cost alternatives
+
Why each was selected
```

## Step 7 --- Routine

``` text
Morning
Night
Weekly
```

## Step 8 --- Roadmap

``` text
Week 1
Week 2
Week 3
Week 4
```

## Step 9 --- Progress

``` text
Better / Same / Worse
+
Adherence
+
Optional Image
```

## Step 10 --- Continuous Assistant

``` text
"How are you doing today?"

"Do you want to update your progress?"

"A tracked product is now on sale."

"Your weekly check-in is ready."
```

------------------------------------------------------------------------

# 47. Core Product Loop

The most important long-term product loop is:

``` text
              ┌───────────────┐
              │    ASSESS     │
              └───────┬───────┘
                      ↓
              ┌───────────────┐
              │   ANALYZE     │
              └───────┬───────┘
                      ↓
              ┌───────────────┐
              │  RECOMMEND    │
              └───────┬───────┘
                      ↓
              ┌───────────────┐
              │    ROUTINE    │
              └───────┬───────┘
                      ↓
              ┌───────────────┐
              │    FOLLOW     │
              └───────┬───────┘
                      ↓
              ┌───────────────┐
              │    TRACK      │
              └───────┬───────┘
                      ↓
              ┌───────────────┐
              │    REVIEW     │
              └───────┬───────┘
                      │
                      └──────────→ ASSESS AGAIN
```

This loop is the central product concept.

------------------------------------------------------------------------

# 48. Final Product Definition

> **The Personal Care Intelligence Platform is an AI-assisted system
> designed to help users understand and manage multiple aspects of
> personal care. It combines user profiles, structured assessments,
> optional image analysis, machine-learning recommendations, ingredient
> and product intelligence, budget constraints, environmental context,
> personalized routines, progress roadmaps, and notifications into a
> continuous personal-care journey.**

The college mini-project will implement a focused subset of this
platform while preserving the architecture required for future
expansion.

------------------------------------------------------------------------

# 49. Final Strategic Direction

The project should be developed in two parallel dimensions:

## What We Build Now

``` text
Skin
+
Hair
+
Scalp
+
Questionnaire
+
CNN
+
Random Forest
+
Cosine Similarity
+
Budget
+
Water Context
+
Recommendations
+
Roadmap
+
Progress
+
Deal Alerts
```

## What We Build Toward

``` text
                 PERSONAL CARE INTELLIGENCE
                           │
      ┌────────────────────┼────────────────────┐
      │                    │                    │
  CARE DOMAINS       PRODUCT INTELLIGENCE   ENVIRONMENT
      │                    │                    │
 Skin/Hair/Scalp       Ingredients          Water
 Body/Oral             Compatibility        Climate
 Fragrance             Existing Routine     Pollution
 Lifestyle             Deals                UV
      │                    │                    │
      └────────────────────┼────────────────────┘
                           │
                     USER JOURNEY
                           │
                  Assess → Recommend
                           ↓
                    Routine → Track
                           ↓
                     Review → Adapt
                           │
                           ▼
                    PERSONAL CARE AI
```

The long-term objective is therefore not simply to build a product
recommender.

It is to build a **personal-care intelligence layer around the user**,
where recommendations, routines, environmental context, products,
ingredients, progress, and future AI-agent capabilities work together.
