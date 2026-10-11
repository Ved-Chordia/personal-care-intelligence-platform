**# PRD --- Personal Care Intelligence Platform**



**\*\*Document Version:\*\*** 2.1\\

**\*\*Project Stage:\*\*** College Mini Project → Long-Term Product Vision\\

**\*\*Product Type:\*\*** AI/ML Web-Based Personal Care Platform\\

**\*\*Primary MVP Platform:\*\*** Web\\

**\*\*Backend:\*\*** Flask\\

**\*\*Database:\*\*** MySQL\\

**\*\*Machine Learning:\*\*** Scikit-learn + CNN-based image analysis\\

**\*\*Frontend:\*\*** HTML, CSS, JavaScript, Bootstrap



\------------------------------------------------------------------------



**# 1. Executive Summary**



**## 1.1 Product Name**



**\*\*Personal Care Intelligence Platform\*\***



Working project title:



**\*\*AI-Based Overall Personal Care Recommendation System\*\***



**## 1.2 Product Vision**



The Personal Care Intelligence Platform is designed to evolve from a

college mini-project recommendation system into a broader AI-assisted

personal-care ecosystem.



The platform will help users:



\> **\*\*Understand → Assess → Recommend → Plan → Follow → Track → Improve\*\***



Instead of treating personal care as a single product recommendation

problem, the platform will consider multiple connected areas of a user's

personal-care journey:



\-   Skin care

\-   Hair care

\-   Scalp care

\-   Body care

\-   Oral care

\-   Fragrance

\-   Lifestyle context

\-   Environmental factors

\-   Products

\-   Ingredients

\-   Routines

\-   Progress

\-   Budget

\-   Deals



The initial college implementation will focus on a realistic and

testable subset of this vision. The larger architecture will remain

modular so that additional personal-care domains can be added after the

college project.



\------------------------------------------------------------------------



**# 2. Product Philosophy**



The platform should not simply answer:



\> "What product should I buy?"



It should answer:



\> "What personal-care approach is appropriate for my current needs,

\> circumstances, budget, and goals, and how can I track it over time?"



This creates a continuous user journey:



\`\`\` text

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

\`\`\`



\------------------------------------------------------------------------



**# 3. Problem Statement**



Users often struggle with personal-care decisions because their

requirements differ according to:



\-   Skin type

\-   Hair type

\-   Scalp condition

\-   Personal concerns

\-   Budget

\-   Lifestyle

\-   Environment

\-   Water quality

\-   Existing routine

\-   Existing products

\-   Ingredient preferences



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



\------------------------------------------------------------------------



**# 4. Product Vision**



**## 4.1 Long-Term Vision**



\`\`\` text

                    PERSONAL CARE AI

                           │

       ┌───────────────────┼────────────────────┐

       │                   │                    │

     BODY                 MIND                ENVIRONMENT

       │                   │                    │

       └───────────────────┼────────────────────┘

                           │

                    PERSONAL PROFILE

                           │

        ┌──────────────────┼──────────────────┐

        │                  │                  │

       SKIN              HAIR               SCALP

        │                  │                  │

        └──────────────────┼──────────────────┘

                           │

        ┌──────────────────┼──────────────────┐

        │                  │                  │

      ORAL             FRAGRANCE          LIFESTYLE

        │                  │                  │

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

\`\`\`



\------------------------------------------------------------------------



**# 5. Personal Care Domains**



The long-term system is intended to support multiple personal-care

domains.



**## 5.1 Skin Care**



Potential areas:



\-   Skin type

\-   Acne-like concerns

\-   Dryness

\-   Oiliness

\-   Redness

\-   Dark spots

\-   Uneven appearance

\-   Other supported dataset classes



**## 5.2 Hair Care**



Potential areas:



\-   Hair type

\-   Dry hair

\-   Oily hair

\-   Frizz

\-   Hair-fall-related concerns

\-   Hair damage

\-   Hair-care routine



**## 5.3 Scalp Care**



Potential areas:



\-   Dry scalp

\-   Oily scalp

\-   Dandruff-related concerns

\-   Scalp sensitivity

\-   Scalp-care routine



**## 5.4 Body Care**



Future areas:



\-   Body wash

\-   Body moisturization

\-   Body-care routine

\-   Dryness-related concerns

\-   Product recommendations



**## 5.5 Oral Care**



Future areas:



\-   Toothpaste

\-   Mouthwash

\-   Oral-care routines

\-   Sensitivity-related product categories



This area should remain informational and should not be treated as

dental diagnosis.



**## 5.6 Fragrance**



Future areas:



\-   Perfumes

\-   Deodorants

\-   Fragrance preferences

\-   Occasion-based suggestions

\-   Seasonal suggestions



**## 5.7 Lifestyle Context**



Potential contextual factors:



\-   Sleep

\-   Hydration

\-   Exercise

\-   Diet-related context

\-   Stress/self-reported lifestyle factors

\-   Routine consistency



These factors should be treated as context rather than as diagnostic

inputs.



\------------------------------------------------------------------------



**# 6. Environmental Intelligence**



Personal care can be influenced by the user's environment.



The platform may eventually consider:



\`\`\` text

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

\`\`\`



**## 6.1 Water Quality**



The college MVP will use state-level water-quality information as an

estimated regional context.



Example:



\`\`\` text

State

  ↓

Estimated Water Hardness

  ↓

Recommendation Context

\`\`\`



The system must not represent state-level data as the exact water

quality of a user's home.



**## 6.2 Future Environmental Expansion**



The long-term system may support:



\`\`\` text

State

\+

City

\+

Optional TDS/Hardness

\+

Climate

\+

Humidity

\+

Pollution

\+

UV

\`\`\`



This creates an environmental context engine.



\------------------------------------------------------------------------



**# 7. Target Users**



**## Primary User**



People looking for personalized guidance for:



\-   Skin

\-   Hair

\-   Scalp

\-   Body care

\-   Oral care

\-   Fragrance

\-   Product selection

\-   Routine building

\-   Progress tracking



**## Example User**



\`\`\` text

Skin: Oily

Concern: Acne-like

Hair: Dry

Scalp: Normal

State: Karnataka

Budget: ₹500

\`\`\`



The user may optionally upload an image.



The system then combines the available information to create a

personalized recommendation and care roadmap.



\------------------------------------------------------------------------



**# 8. Core Product Journey**



\`\`\` text

                    USER

                     │

                     ▼

                Assessment

                     │

             ┌───────┴────────┐

             │                │

       Questionnaire        Image

             │                │

             │               CNN

             │                │

             └───────┬────────┘

                     │

              Personal Profile

                     │

          ┌──────────┼──────────┐

          │          │          │

       Concerns    Budget    Environment

          │          │          │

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

          │                     │

      Deal Alerts          Check-ins

\`\`\`



\------------------------------------------------------------------------



**# 9. Product Modules**



The complete platform is divided into the following modules:



1\.  User Profile

2\.  Personal-Care Assessment

3\.  Image Analysis

4\.  Concern Classification

5\.  Recommendation Engine

6\.  Ingredient Intelligence

7\.  Product Compatibility

8\.  Budget Engine

9\.  Environmental Intelligence

10\. Routine Builder

11\. Personal Roadmap

12\. Progress Tracking

13\. Feedback Engine

14\. Deal Tracking

15\. Notification System

16\. Conversational Assistant

17\. Long-Term AI Agent

18\. Analytics and Administration



\------------------------------------------------------------------------



**# 10. User Profile Module**



The platform shall maintain a user profile containing relevant

information.



**## Profile Fields**



\-   User ID

\-   Name

\-   Email

\-   Age

\-   Optional demographic information required by the final model

\-   State

\-   Skin type

\-   Hair type

\-   Scalp condition

\-   Personal-care concerns

\-   Budget

\-   Lifestyle preferences

\-   Notification preferences



The profile should be editable.



\------------------------------------------------------------------------



**# 11. Assessment Module**



The assessment module shall collect structured information.



**## Skin**



\-   Oily

\-   Dry

\-   Combination

\-   Normal

\-   Sensitive



**## Hair**



\-   Dry

\-   Oily

\-   Normal

\-   Curly

\-   Straight

\-   Wavy



**## Scalp**



\-   Dry

\-   Oily

\-   Dandruff-related

\-   Sensitive

\-   Normal



**## Concerns**



The available concerns must match the supported datasets and trained

models.



The system should not advertise classes that the underlying model cannot

actually identify.



\------------------------------------------------------------------------



**# 12. Image Intelligence Module**



The system shall support optional image-based analysis.



**## Pipeline**



\`\`\` text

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

\`\`\`



The CNN should be treated as an AI-assisted visual classification

component.



It should not be represented as a medical diagnosis system.



**## Image Analysis Output**



Example:



\`\`\` text

Possible visible concern:

Acne-like concern



Confidence:

87%



Next step:

Complete your personal-care assessment.

\`\`\`



\------------------------------------------------------------------------



**# 13. Multimodal Intelligence**



The platform should combine:



\`\`\` text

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

\`\`\`



into a unified user context.



This is an important distinction from a system that relies only on an

image classifier.



\------------------------------------------------------------------------



**# 14. Recommendation Engine**



The recommendation engine will combine machine-learning and rule-based

components.



**## Planned components**



**### Random Forest**



Used for supported classification/prediction tasks.



**### Cosine Similarity**



Used to compare user attributes with product attributes and rank

compatible products.



**### Rule/Constraint Layer**



Used for:



\-   Budget

\-   Availability

\-   Supported concern

\-   Product category

\-   User preferences

\-   Environmental context



**## Pipeline**



\`\`\` text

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

\`\`\`



\------------------------------------------------------------------------



**# 15. Recommendation Compatibility Score**



The long-term system may produce a recommendation compatibility score.



Example:



\`\`\` text

Product A

Compatibility: High



Product B

Compatibility: Medium



Product C

Compatibility: Lower

\`\`\`



The score should describe compatibility with the system's modeled

attributes.



It must not be represented as a medical probability or guarantee of

effectiveness.



\------------------------------------------------------------------------



**# 16. Recommendation Explanation Engine**



Each recommendation should explain relevant factors.



Example:



\`\`\` text

Why this was recommended:



✓ Matches selected skin type

✓ Relevant to selected concern

✓ Within selected budget

✓ Matches available product attributes

✓ Environmental context considered

\`\`\`



The explanation must reflect actual features used by the recommendation

pipeline.



\------------------------------------------------------------------------



**# 17. Ingredient Intelligence**



A long-term feature will allow the platform to understand products at

ingredient level.



**## Architecture**



\`\`\` text

User Concern

      ↓

Desired / Relevant Ingredient Profile

      ↓

Product Ingredients

      ↓

Ingredient Matching

      ↓

Compatibility Analysis

\`\`\`



Example:



\`\`\` text

Concern

  ↓

Ingredient Profile

  ↓

Product Comparison

\`\`\`



The system should distinguish between:



\-   Ingredient presence

\-   Ingredient relevance

\-   Product compatibility



It should not automatically imply that an ingredient guarantees

treatment.



\------------------------------------------------------------------------



**# 18. Product Compatibility Checker**



The user should eventually be able to ask:



\> "Is this product suitable for me?"



**## Input**



\-   Product name

\-   Product information

\-   Product image or ingredient list, where supported



**## Analysis**



\`\`\` text

Product

   +

Ingredients

   +

User Profile

   +

Current Routine

   +

Budget

\`\`\`



**## Output**



\`\`\` text

Compatibility Analysis



Skin match: ✓

Concern match: ✓

Budget: ✓

Routine duplication: Possible

\`\`\`



The system should explain the reasons.



\------------------------------------------------------------------------



**# 19. Existing Routine Awareness**



The long-term platform should know what the user is already using.



Example:



\`\`\` text

Current Routine

│

├── Cleanser

├── Moisturizer

└── Sunscreen

\`\`\`



When evaluating a new product:



\`\`\` text

New Product

     ↓

Current Routine

     ↓

Ingredient / Category Comparison

     ↓

Potential Duplication

     ↓

Compatibility

\`\`\`



This helps the platform answer:



\> "Do I actually need this product?"



\------------------------------------------------------------------------



**# 20. Budget Intelligence**



The budget engine shall influence recommendations.



**## Example Budget Levels**



\`\`\` text

₹0

₹1–₹500

₹501–₹1000

₹1000+

\`\`\`



**## Zero-Budget Mode**



A zero budget should not automatically mean that the system can generate

arbitrary home remedies.



Instead it should provide:



\-   Free routine guidance

\-   Lifestyle/context guidance

\-   Curated low-risk care information

\-   Existing household-care options where supported

\-   Educational information



Home-care recommendations should come from a curated knowledge base.



\------------------------------------------------------------------------



**# 21. Routine Builder**



The system should eventually create routines rather than only product

lists.



**## Routine Structure**



\`\`\` text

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

\`\`\`



The routine should be generated from the user's profile and selected

goals.



\------------------------------------------------------------------------



**# 22. Personal Care Roadmap**



The roadmap converts recommendations into a journey.



Example:



\`\`\` text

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

\`\`\`



Each stage may contain:



\-   Task

\-   Date

\-   Status

\-   Reminder

\-   Feedback

\-   Notes



\------------------------------------------------------------------------



**# 23. Progress Tracking**



Users can record:



\-   Better

\-   Same

\-   Worse

\-   Routine adherence

\-   New concerns

\-   Notes

\-   Optional image

\-   Personal observations



**## Progress Timeline**



\`\`\` text

Assessment

     ↓

Week 2

     ↓

Week 4

     ↓

Week 6

\`\`\`



The platform should not treat CNN confidence changes as clinical

improvement percentages.



Progress should combine multiple signals where available.



\------------------------------------------------------------------------



**# 24. Progress Intelligence**



The long-term system may combine:



\`\`\` text

Self Report

\+

Routine Adherence

\+

Follow-up Assessment

\+

Optional Image Analysis

\+

User Feedback

\`\`\`



to generate a progress summary.



Example:



\> "Your latest check-in indicates that you feel your skin has improved.

\> Your routine adherence was 82% this period."



The system should clearly distinguish self-reported information from

model-generated observations.



\------------------------------------------------------------------------



**# 25. Deal Intelligence**



The platform should eventually function as a personalized deal

assistant.



**## Flow**



\`\`\` text

Recommended Product

      ↓

Track Product

      ↓

Monitor Price/Deal Data

      ↓

Deal Detected

      ↓

Notify User

\`\`\`



**## College MVP**



Use a manually curated deal table.



**## Future**



Use legitimate product/affiliate APIs where available.



The project should not depend on unstable scraping for the core academic

demonstration.



\------------------------------------------------------------------------



**# 26. Notification System**



Notifications may include:



**### Deal Notification**



\`\`\` text

A tracked product has a new deal.



Previous: ₹499

Current: ₹349

\`\`\`



**### Roadmap Notification**



\`\`\` text

Your Week 3 personal-care check-in is ready.

\`\`\`



**### Progress Reminder**



\`\`\` text

It's time to update your progress.

\`\`\`



The initial system may use email.



\------------------------------------------------------------------------



**# 27. Conversational Personal Care Assistant**



The chatbot should act as the conversational interface to the platform.



Example:



\`\`\` text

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

\`\`\`



The chatbot should use actual project modules rather than inventing

recommendations independently.



\------------------------------------------------------------------------



**# 28. Long-Term AI Agent**



The future system may introduce an agentic layer.



\`\`\` text

                 PERSONAL CARE AGENT

                         │

       ┌─────────────────┼─────────────────┐

       │                 │                 │

   Vision Tool      Recommendation      Routine Tool

       │                 │                 │

      CNN             ML Engine        Roadmap

       │                 │                 │

       ├─────────────────┼─────────────────┤

       │                 │                 │

 Ingredient Tool    Progress Tool      Deal Tool

       │                 │                 │

       └─────────────────┼─────────────────┘

                         │

                    User Response

\`\`\`



The agent would decide which internal capability is required for a

user's request.



The agent should orchestrate validated tools/models rather than become

an unrestricted source of personal-care claims.



\------------------------------------------------------------------------



**# 29. Personal Care Intelligence Graph**



The long-term platform should connect personal-care entities instead of

treating them as isolated features.



\`\`\` text

                         USER

                          │

          ┌───────────────┼────────────────┐

          │               │                │

        SKIN             HAIR             SCALP

          │               │                │

          └───────────────┼────────────────┘

                          │

                  PERSONAL CONCERNS

                          │

          ┌───────────────┼────────────────┐

          │               │                │

       PRODUCTS       INGREDIENTS       ROUTINES

          │               │                │

          └───────────────┼────────────────┘

                          │

                    ENVIRONMENT

                          │

          ┌───────────────┼────────────────┐

          │               │                │

        WATER          CLIMATE          POLLUTION

                          │

                          ↓

                       PROGRESS

                          │

                          ↓

                    AI ASSISTANT

\`\`\`



This graph is the long-term conceptual foundation of the platform.



\------------------------------------------------------------------------



**# 30. Database Architecture**



**## USERS**



\`\`\` text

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

\`\`\`



**## PRODUCTS**



\`\`\` text

product_id

name

brand

category

price

description

source

url

availability

\`\`\`



**## PRODUCT_ATTRIBUTES**



\`\`\` text

product_id

attribute

value

\`\`\`



**## INGREDIENTS**



\`\`\` text

ingredient_id

name

description

\`\`\`



**## PRODUCT_INGREDIENTS**



\`\`\` text

product_id

ingredient_id

\`\`\`



**## WATER_QUALITY**



\`\`\` text

water_id

state

hardness_category

tds_min

tds_max

source

last_updated

notes

\`\`\`



**## ENVIRONMENT**



Future table:



\`\`\` text

environment_id

location

temperature

humidity

pollution

uv_index

season

timestamp

source

\`\`\`



**## RECOMMENDATIONS**



\`\`\` text

recommendation_id

user_id

product_id

score

reason

created_at

\`\`\`



**## ROUTINES**



\`\`\` text

routine_id

user_id

name

domain

created_at

\`\`\`



**## ROUTINE_STEPS**



\`\`\` text

step_id

routine_id

product_id

step_order

time_of_day

frequency

\`\`\`



**## ROADMAPS**



\`\`\` text

roadmap_id

user_id

stage

task

start_date

end_date

status

\`\`\`



**## PROGRESS**



\`\`\` text

progress_id

user_id

roadmap_id

date

self_report

adherence

notes

image_reference

\`\`\`



**## DEALS**



\`\`\` text

deal_id

product_id

platform

old_price

new_price

discount

valid_from

valid_until

source_url

\`\`\`



**## FEEDBACK**



\`\`\` text

feedback_id

user_id

recommendation_id

rating

comment

created_at

\`\`\`



\------------------------------------------------------------------------



**# 31. System Architecture**



\`\`\` text

┌──────────────────────────────────────────────────────────────┐

│                         USER LAYER                           │

│                                                              │

│ Questionnaire │ Image │ Chatbot │ Product Checker │ Dashboard│

└──────────────────────────────┬───────────────────────────────┘

                               │

                               ▼

┌──────────────────────────────────────────────────────────────┐

│                     FLASK APPLICATION                        │

│                                                              │

│ Routes │ APIs │ Authentication │ Sessions │ Scheduler        │

└──────────────────────────────┬───────────────────────────────┘

                               │

                               ▼

┌──────────────────────────────────────────────────────────────┐

│                    PERSONAL CARE AI LAYER                    │

│                                                              │

│ CNN │ Random Forest │ Cosine Similarity │ Rules │ Agent      │

└──────────────────────────────┬───────────────────────────────┘

                               │

                               ▼

┌──────────────────────────────────────────────────────────────┐

│                  INTELLIGENCE / CONTEXT LAYER                │

│                                                              │

│ User │ Concerns │ Budget │ Ingredients │ Environment         │

│ Products │ Existing Routine │ Water │ Progress               │

└──────────────────────────────┬───────────────────────────────┘

                               │

                               ▼

┌──────────────────────────────────────────────────────────────┐

│                       MYSQL DATABASE                         │

│                                                              │

│ Users │ Products │ Ingredients │ Water │ Deals │ Routines    │

│ Recommendations │ Roadmaps │ Progress │ Feedback             │

└──────────────────────────────┬───────────────────────────────┘

                               │

                               ▼

┌──────────────────────────────────────────────────────────────┐

│                    ENGAGEMENT LAYER                          │

│                                                              │

│ Roadmap │ Check-ins │ Progress │ Deals │ Email Notifications │

└──────────────────────────────────────────────────────────────┘

\`\`\`



\------------------------------------------------------------------------



**# 32. Technology Stack**



  Layer              Technology

  ------------------ ----------------------------------------

  Programming        Python

  Frontend           HTML, CSS, JavaScript, Bootstrap

  Backend            Flask

  Machine Learning   Scikit-learn

  Image Analysis     CNN / selected deep-learning framework

  Data Processing    Pandas, NumPy

  Database           MySQL

  Recommendation     Random Forest + Cosine Similarity

  Scheduling         APScheduler

  Email              Flask-Mail / SMTP

  Development        VS Code, Jupyter Notebook

  Version Control    Git / GitHub



\------------------------------------------------------------------------



**# 33. MVP --- College Version**



The college project should not attempt to implement the entire long-term

platform.



**## Must Have**



\`\`\` text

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

\`\`\`



**## Strongly Recommended**



\`\`\` text

CNN Image Module

Personal Roadmap

Progress Check-ins

Manual Deal Dataset

Email Notification

\`\`\`



**## Optional**



\`\`\` text

Basic Chatbot

Ingredient Comparison

Product Compatibility Checker

\`\`\`



\------------------------------------------------------------------------



**# 34. Phase 2 --- Advanced Platform**



After the MVP:



\`\`\` text

CNN improvement

\+

Ingredient Intelligence

\+

Product Compatibility

\+

Existing Routine Awareness

\+

Better Roadmaps

\+

Progress Intelligence

\+

Environmental Context

\`\`\`



\------------------------------------------------------------------------



**# 35. Phase 3 --- Personal Care Ecosystem**



Expand from:



\`\`\` text

Skin

Hair

Scalp

\`\`\`



to:



\`\`\` text

Skin

Hair

Scalp

Body

Oral

Fragrance

Lifestyle

Environment

\`\`\`



Each domain should use a common platform architecture.



\------------------------------------------------------------------------



**# 36. Phase 4 --- Intelligent Personal Care Assistant**



Introduce:



\`\`\` text

Conversational AI

\+

Tool Calling

\+

Personal Profile

\+

Recommendation Engine

\+

Routine Engine

\+

Progress Engine

\+

Deal Engine

\`\`\`



The user should eventually be able to communicate naturally:



\> "My skin has been getting drier recently. I also moved to a place with

\> harder water. What should I change in my routine?"



The assistant would use the relevant internal modules to construct a

response.



\------------------------------------------------------------------------



**# 37. Phase 5 --- Long-Term Product**



The long-term platform could become:



\`\`\` text

                 PERSONAL CARE ECOSYSTEM

                           │

       ┌───────────────────┼────────────────────┐

       │                   │                    │

  CARE INTELLIGENCE   PRODUCT INTELLIGENCE   PROGRESS

       │                   │                    │

       ├── Skin            ├── Products         ├── Roadmap

       ├── Hair            ├── Ingredients      ├── Check-ins

       ├── Scalp           ├── Compatibility    ├── History

       ├── Body            └── Deals            └── Feedback

       ├── Oral

       └── Fragrance

                           │

                    ENVIRONMENT

                           │

              Water │ Climate │ Pollution

                           │

                           ▼

                     AI ASSISTANT

\`\`\`



\------------------------------------------------------------------------



**# 38. Safety and Trust**



The system must clearly distinguish between:



\-   AI-assisted classification

\-   Product recommendation

\-   Lifestyle/contextual guidance

\-   Medical diagnosis



The system must not claim to diagnose diseases.



It must not claim that a product will cure a condition.



It must not generate arbitrary home remedies without a curated knowledge

base.



It should provide a low-confidence/uncertain state when model output is

unreliable.



Users should be encouraged to seek appropriate professional advice for

persistent, severe, or concerning issues.



\------------------------------------------------------------------------



**# 39. Privacy**



The system should:



\-   Minimize personal information collection.

\-   Hash passwords securely.

\-   Restrict user data access.

\-   Protect facial images.

\-   Avoid public exposure of uploaded images.

\-   Provide data deletion capabilities in production.

\-   Clearly communicate how images and personal data are used.



\------------------------------------------------------------------------



**# 40. Explainability**



The platform should explain:



\`\`\` text

Why was this concern detected?

Why was this product recommended?

Why was this product filtered?

How did budget affect the recommendation?

How did environment affect the recommendation?

Why is this routine being suggested?

\`\`\`



The system should distinguish:



\`\`\` text

Model output

vs.

Rule-based decision

vs.

User-provided information

vs.

Curated knowledge

\`\`\`



\------------------------------------------------------------------------



**# 41. Success Criteria**



The college MVP is successful when a user can:



1\.  Create a profile.

2\.  Complete an assessment.

3\.  Enter skin/hair/scalp information.

4\.  Enter budget.

5\.  Select a state.

6\.  Receive water-quality context.

7\.  Optionally upload an image.

8\.  Receive supported CNN analysis.

9\.  Receive personalized recommendations.

10\. Understand why recommendations were generated.

11\. Start a roadmap.

12\. Complete a progress check-in.

13\. Track a product deal where deal data is available.

14\. Receive an email notification.



The long-term platform succeeds when the same architecture can support

multiple personal-care domains and maintain a continuous user journey.



\------------------------------------------------------------------------



**# 42. ML Evaluation**



**## Random Forest**



Evaluate using appropriate available labels:



\-   Accuracy

\-   Precision

\-   Recall

\-   F1-score

\-   Confusion matrix



**## CNN**



Evaluate using:



\-   Accuracy

\-   Precision

\-   Recall

\-   F1-score

\-   Confusion matrix

\-   Validation performance

\-   Test performance



**## Recommendation System**



Evaluate:



\-   Top-K relevance

\-   Recommendation consistency

\-   Budget compliance

\-   User feedback

\-   Coverage of supported product categories



Metrics should be reported from actual experiments rather than

predetermined.



\------------------------------------------------------------------------



**# 43. Risks**



  -----------------------------------------------------------------------

  Risk                    Impact                  Mitigation

  ----------------------- ----------------------- -----------------------

  Scope becomes too large High                    Separate MVP and future

                                                  roadmap



  Small CNN dataset       High                    Limit classes and

                                                  evaluate carefully



  Poor image quality      High                    Validation and

                                                  confidence handling



  Incorrect product data  High                    Curate and validate

                                                  datasets



  State-level water data  Medium                  Present as regional

  too broad                                       estimate



  Web scraping            High                    Curated deal dataset

  instability                                     for MVP



  Hallucinated home       High                    Curated knowledge base

  remedies                                        



  Recommendation bias     Medium                  Test across multiple

                                                  user profiles



  Privacy issues with     High                    Secure storage and

  facial images                                   access control



  Too many personal-care  Medium                  Build a reusable domain

  domains                                         architecture



  Overreliance on chatbot Medium                  Keep actual

                                                  intelligence in

                                                  dedicated modules

  -----------------------------------------------------------------------



\------------------------------------------------------------------------



**# 44. Development Roadmap**



**## Phase 1 --- Foundation**



\`\`\` text

Requirements

↓

Datasets

↓

Database

↓

Flask structure

↓

Frontend

\`\`\`



**## Phase 2 --- Recommendation Intelligence**



\`\`\` text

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

\`\`\`



**## Phase 3 --- Environmental Context**



\`\`\` text

State Data

↓

Water Hardness

↓

Recommendation Integration

\`\`\`



**## Phase 4 --- Visual Intelligence**



\`\`\` text

Image Dataset

↓

Preprocessing

↓

CNN

↓

Evaluation

↓

Flask Integration

\`\`\`



**## Phase 5 --- Personalization**



\`\`\` text

Routine

↓

Roadmap

↓

Progress

↓

Feedback

\`\`\`



**## Phase 6 --- Engagement**



\`\`\` text

Deals

↓

Scheduler

↓

Email

\`\`\`



**## Phase 7 --- Intelligence Expansion**



\`\`\` text

Ingredients

↓

Product Compatibility

↓

Existing Routine

↓

Environmental Intelligence

\`\`\`



**## Phase 8 --- AI Assistant**



\`\`\` text

Chatbot

↓

Tool Orchestration

↓

Personal Care Agent

\`\`\`



\------------------------------------------------------------------------



**# 45. Future Feature Matrix**



  Feature                   College MVP   Advanced   Long-Term

  ----------------------- ------------- ---------- -----------

  Skin                                ✓          ✓           ✓

  Hair                                ✓          ✓           ✓

  Scalp                               ✓          ✓           ✓

  Body                              ---          ✓           ✓

  Oral                              ---        ---           ✓

  Fragrance                         ---        ---           ✓

  Questionnaire                       ✓          ✓           ✓

  CNN                       Recommended          ✓           ✓

  Random Forest                       ✓          ✓           ✓

  Cosine Similarity                   ✓          ✓           ✓

  Water Quality                       ✓          ✓           ✓

  Climate                           ---          ✓           ✓

  Pollution                         ---          ✓           ✓

  UV                                ---          ✓           ✓

  Ingredients                  Optional          ✓           ✓

  Product Compatibility        Optional          ✓           ✓

  Routine Builder           Recommended          ✓           ✓

  Roadmap                   Recommended          ✓           ✓

  Progress                  Recommended          ✓           ✓

  Deal Alerts               Recommended          ✓           ✓

  Chatbot                      Optional          ✓           ✓

  AI Agent                          ---     Future           ✓



\------------------------------------------------------------------------



**# 46. Example Full User Experience**



**## Step 1 --- User enters the platform**



\`\`\` text

Welcome to Personal Care AI



What would you like help with?



[ Skin ]

[ Hair ]

[ Scalp ]

[ Body ]

[ Oral ]

[ Fragrance ]

[ Full Assessment ]

\`\`\`



**## Step 2 --- User chooses Full Assessment**



\`\`\` text

Skin Type

Hair Type

Scalp

Concerns

Lifestyle

Budget

Location

\`\`\`



**## Step 3 --- Optional image**



\`\`\` text

Upload a facial image

\`\`\`



**## Step 4 --- AI analysis**



\`\`\` text

Questionnaire

\+

CNN

\+

Environment

\+

Budget

\`\`\`



**## Step 5 --- Personal Care Profile**



\`\`\` text

YOUR PROFILE



Skin: Oily

Concern: Acne-like

Hair: Dry

Scalp: Normal

Water Context: Hard

Budget: ₹500

\`\`\`



**## Step 6 --- Recommendations**



\`\`\` text

Recommended Products

\+

Free/low-cost alternatives

\+

Why each was selected

\`\`\`



**## Step 7 --- Routine**



\`\`\` text

Morning

Night

Weekly

\`\`\`



**## Step 8 --- Roadmap**



\`\`\` text

Week 1

Week 2

Week 3

Week 4

\`\`\`



**## Step 9 --- Progress**



\`\`\` text

Better / Same / Worse

\+

Adherence

\+

Optional Image

\`\`\`



**## Step 10 --- Continuous Assistant**



\`\`\` text

"How are you doing today?"



"Do you want to update your progress?"



"A tracked product is now on sale."



"Your weekly check-in is ready."

\`\`\`



\------------------------------------------------------------------------



**# 47. Core Product Loop**



The most important long-term product loop is:



\`\`\` text

              ┌───────────────┐

              │    ASSESS     │

              └───────┬───────┘

                      ↓

              ┌───────────────┐

              │   ANALYZE     │

              └───────┬───────┘

                      ↓

              ┌───────────────┐

              │  RECOMMEND    │

              └───────┬───────┘

                      ↓

              ┌───────────────┐

              │    ROUTINE    │

              └───────┬───────┘

                      ↓

              ┌───────────────┐

              │    FOLLOW     │

              └───────┬───────┘

                      ↓

              ┌───────────────┐

              │    TRACK      │

              └───────┬───────┘

                      ↓

              ┌───────────────┐

              │    REVIEW     │

              └───────┬───────┘

                      │

                      └──────────→ ASSESS AGAIN

\`\`\`



This loop is the central product concept.



\------------------------------------------------------------------------



**# 48. Final Product Definition**



\> \*\*The Personal Care Intelligence Platform is an AI-assisted system

\> designed to help users understand and manage multiple aspects of

\> personal care. It combines user profiles, structured assessments,

\> optional image analysis, machine-learning recommendations, ingredient

\> and product intelligence, budget constraints, environmental context,

\> personalized routines, progress roadmaps, and notifications into a

\> continuous personal-care journey.\*\*



The college mini-project will implement a focused subset of this

platform while preserving the architecture required for future

expansion.



\------------------------------------------------------------------------



**# 50. Implementation Clarifications and Decisions**

This section converts the product vision into implementation rules. If an earlier illustrative example conflicts with a rule in this section, use this section for MVP implementation decisions. Long-term features remain part of the vision but must not be represented as completed MVP functionality.

**## 50.1 MVP Scope and Feature Gates**

The MVP supports skin, hair, and scalp assessment through structured questionnaires. A feature is considered implemented only when its data, backend service, user interface, and tests are available.

**MVP core:**

- Account registration, login, logout, and an editable profile.
- Skin, hair, and scalp questionnaires, with supported concerns clearly defined.
- Curated product dataset with source, price, currency, category, ingredients where verified, and last-verification metadata.
- MySQL persistence and Flask service/API integration.
- Deterministic safety, category, availability, preference, and budget constraints.
- Cosine-similarity ranking where the product attributes and user features are defined and tested.
- Random Forest only for a specific documented prediction/classification task with a defined target, labelled data, baseline, evaluation metrics, and saved model version. It must not be included merely to claim that the platform uses ML.
- State-level water-quality context shown explicitly as a regional estimate, with source and date.
- Recommendation explanations that state only factors actually used by the pipeline.

**Conditional features:**

- CNN image analysis is enabled only for the exact classes supported by an available, appropriately licensed dataset and a trained and evaluated model. Until that gate is met, image analysis must be labelled unavailable or remain disabled; the questionnaire still works.
- Routine, roadmap, progress check-ins, manual deals, and email notifications can be added after the core assessment and recommendation flow is reliable.
- Ingredient comparison, product compatibility checking, and a basic chatbot are optional MVP extensions. The chatbot must call the same validated backend services rather than maintain separate recommendation logic.

Body care, oral care, fragrance, broad environmental data, and an autonomous AI agent remain future-phase features unless the team explicitly revises scope.

**## 50.2 Authentication and Account Requirements**

- Email addresses must be unique after a consistent normalization step.
- Store only securely hashed passwords; never store or log plaintext passwords.
- Support registration, login, logout, session invalidation, and authorization checks for user-owned records.
- Protect state-changing browser requests against CSRF and apply reasonable rate limits to authentication endpoints.
- Validate all user input on the server, even when the frontend also validates it.
- Password reset and email verification may be staged after the core login flow, but their status must be stated accurately in the interface and documentation.
- Account deletion must remove or anonymize associated profile and user-generated records according to the documented retention policy. Shared catalogue records must not be deleted when an account is deleted.

**## 50.3 Database Design Rules**

Use InnoDB tables, explicit primary keys, foreign keys, appropriate indexes, timestamps, and deliberate delete behavior. Use UTC for stored timestamps and convert for display. Store money as `DECIMAL`, not floating-point values. Use `DECIMAL` or suitable numeric types for model scores and measured values. Do not use a single generic text field where a controlled value, foreign key, or typed column is required.

The following is the logical schema specification; exact column lengths and migrations should be finalized in the SQLAlchemy models and migration files.

| Table | Purpose and important fields | Relationships / constraints |
|---|---|---|
| `users` | `id`, `name`, normalized `email`, `password_hash`, `is_active`, optional `email_verified_at`, `created_at`, `updated_at` | Unique email; authentication identity only; no plaintext password |
| `user_profiles` | `user_id`, `age` (optional), `state_code`, preferences, budget amount/currency, created/updated timestamps | One-to-one with `users`; profile fields are editable; collect only fields required for the product |
| `notification_preferences` | `user_id`, email-enabled flags by notification type, created/updated timestamps | One row per user; default to opt-in only where appropriate and clearly communicate settings |
| `assessments` | `id`, `user_id`, status, assessment date, relevant routine/lifestyle answers, source, created timestamp | Many per user; preserve historical assessments instead of silently overwriting them |
| `assessment_concerns` | `id`, `assessment_id`, domain, controlled concern code, optional user-reported severity | Foreign key to assessment; concern codes must match supported questionnaire/model capabilities |
| `image_analyses` | `id`, `user_id`, optional `assessment_id`, storage key or temporary-processing reference, supported domain/class, confidence, model version, status, consent timestamp, created/deletion timestamps | Separate from the profile; never store public image URLs; store only necessary metadata; access controlled |
| `products` | `id`, name, brand, domain/category, description, price, currency, product URL, marketplace/source, availability status, source verification date, created/updated timestamps | Price and availability may be unknown; unknown values must not be treated as verified facts |
| `product_attributes` | `id`, `product_id`, attribute code, attribute value, source/verification metadata | Index product and attribute code; only use documented attributes for similarity ranking |
| `ingredients` | `id`, canonical name, description, source, verification metadata | Canonical ingredient records; descriptions must be evidence-aware and not promise treatment |
| `product_ingredients` | `product_id`, `ingredient_id`, optional position and source/verification metadata | Composite unique key on product and ingredient; missing ingredient data must remain “unknown,” not “ingredient-free” |
| `water_quality` | `id`, geographic level, state/region code, hardness category/value/unit, optional TDS range/unit, source URL/name, observed/effective date, last verified timestamp, data type (`measured`, `reported`, or `estimated`), notes | Regional estimate must never be presented as a household measurement; preserve provenance and uncertainty |
| `recommendations` | `id`, `user_id`, `assessment_id`, algorithm/rules version, generated timestamp, summary/context metadata | One generated recommendation set may contain multiple items; retain enough version metadata to explain historical output |
| `recommendation_items` | `id`, `recommendation_id`, optional `product_id`, rank, score, explanation, filter/result status | A product can be absent for a valid reason; store actual factors and avoid fabricated explanations |
| `routines` | `id`, `user_id`, name, domain, status, created/updated timestamps | Many per user; routine may exist without a purchased product |
| `routine_steps` | `id`, `routine_id`, optional `product_id`, step order, time of day, frequency, instructions, source | Ordered steps; preserve curated guidance provenance |
| `roadmaps` | `id`, `user_id`, linked assessment/recommendation where applicable, title, start/end dates, status | User-owned roadmap; foreign keys should not cascade into shared catalogue data |
| `roadmap_tasks` | `id`, `roadmap_id`, title, due date, status, reminder settings, completion timestamp, notes | Tasks belong to a roadmap; validate ownership through the parent record |
| `progress_checkins` | `id`, `user_id`, optional roadmap/task/assessment reference, date, self-report, adherence value, notes, optional image-analysis reference | Distinguish user-reported outcomes from model outputs; images follow image-retention rules |
| `deals` | `id`, `product_id`, platform, old/new price, currency, source URL, valid-from/until, last verified timestamp, status | Reject invalid prices/date ranges; expired or stale deals must not be shown as current |
| `product_watchlists` | `id`, `user_id`, `product_id`, target price (optional), created timestamp | Unique user/product pair; supports tracking products for deal alerts |
| `notifications` | `id`, `user_id`, type, related record reference, delivery channel, status, scheduled/sent timestamps, error summary | Track delivery status without logging sensitive personal-care content unnecessarily |
| `feedback` | `id`, `user_id`, optional `recommendation_id`, rating, comment, created timestamp | Validate rating range and user ownership; feedback is not automatically a verified outcome |
| `model_versions` | `id`, model name/type, version, task, dataset version, supported classes, evaluation metrics, artifact reference, trained timestamp, active flag | Model output must be traceable to a model version; never commit model secrets or sensitive training data |
| `knowledge_entries` | `id`, domain, topic/code, approved content, source, review status, reviewer/review date, version | Only approved entries may power safety-sensitive guidance or home-care suggestions |

Create indexes for foreign keys and common lookups, including normalized email, product category/domain, product availability, assessment/user/date, recommendation/user/date, deals/product/validity, and scheduled notification status. Use migrations rather than relying on ad hoc manual schema changes. Seed/demo data must be clearly identified and must not be presented as live or verified marketplace data.

**## 50.4 Product Data Quality and Budget Enforcement**

- Every catalogue product should record its source and the last date its price, availability, and product URL were checked.
- If price or currency is missing or stale, do not claim that the item is within budget. Exclude it from strict budget-filtered results or clearly mark its price as unverified.
- Budget filtering is a hard constraint, not merely a ranking feature. A product above the selected budget must not appear as a budget-compliant recommendation.
- Budget `0` returns curated free guidance and supported low-risk options; it must not trigger arbitrary generated home remedies.
- Do not infer product ingredients, effectiveness, compatibility, or marketplace availability when the supporting data is absent.
- Recommendations must be reproducible enough to explain why an item was included, filtered, or ranked.

**## 50.5 Machine-Learning Readiness and Uncertainty**

Before a model is integrated, document its intended task, input features, target/classes, dataset source and licence, preprocessing, train/validation/test split, baseline, evaluation metrics, known limitations, and supported output labels. Avoid data leakage between splits. Save the model version and dataset version with each inference record where practical.

For classification, define a confidence/uncertainty policy and a fallback response. A low-confidence or unsupported result must not be converted into a definitive concern or a medical claim. Report measured evaluation results only after running the experiment. Recommendation compatibility scores describe matching against available catalogue attributes; they are not probabilities of treatment success.

**## 50.6 Environmental Data Provenance**

Every environmental record must identify its geographic scope, source, units, date, and whether it is measured, reported, or estimated. State-level values provide context only. If no trustworthy data is available for a region, show “data unavailable” rather than inventing a value. Environmental factors should influence recommendations only when a documented rule or evaluated model uses them.

**## 50.7 Image Consent, Storage, and Deletion**

- Image upload is optional and requires a clear explanation of purpose and consent before processing.
- Validate MIME type and actual file content, limit file size, generate safe server-side names, and store files outside publicly served directories.
- Restrict access to the owning user and authorized backend services; never expose raw filesystem paths or public image URLs.
- Prefer temporary processing and avoid retaining raw images unless retention is necessary and clearly explained.
- Define a retention period and implement deletion for raw images independently of image-analysis metadata. Account deletion must also remove or anonymize related image records and files according to policy.
- Do not include images, credentials, passwords, or sensitive personal-care details in routine application logs.

**## 50.8 Safety and Knowledge-Base Controls**

The platform is informational and is not a diagnostic service. Use only approved knowledge-base entries for home-care guidance and safety-sensitive claims. Display uncertainty for unsupported or low-confidence outputs and advise users to seek qualified professional guidance for severe, persistent, worsening, or concerning symptoms. Do not state that a product or ingredient will cure a condition. Keep user-reported information, model output, rule-based decisions, and curated knowledge visibly distinct.

**## 50.9 Backend Service Boundaries**

Keep Flask routes thin. Routes should validate request shape, authenticate/authorize the user, call a service, and return a response. Core logic belongs in dedicated services, at minimum:

- `auth_service`: registration, login-related operations, session/account controls.
- `profile_service`: profile reads and updates.
- `assessment_service`: validation and persistence of assessment answers.
- `product_service`: catalogue lookup and product-data quality checks.
- `recommendation_service`: hard constraints, candidate filtering, similarity ranking, explanations, and output persistence.
- `environment_service`: provenance-aware regional context.
- `image_analysis_service`: upload validation, model invocation, confidence policy, and retention handling.
- `routine_service`, `roadmap_service`, and `progress_service`: personal plans and check-ins.
- `deal_service` and `notification_service`: deal validation, scheduling, delivery, and failure handling.

The chatbot, if implemented, must call these services and must not bypass their authorization, budget, safety, or data-quality rules.

**## 50.10 Testing and Release Gates**

The existing Flask homepage/health/404 tests verify only basic endpoints; they do not establish coverage of business logic. Add tests in layers:

1. Unit tests for authentication validation, budget enforcement, product filtering, similarity ranking, explanations, data provenance, low-confidence behavior, and deletion rules.
2. Database integration tests for migrations, foreign keys, uniqueness, ownership checks, and transaction behavior.
3. API tests for success, invalid input, unauthenticated requests, unauthorized access, empty catalogue results, stale data, and unavailable model/data scenarios.
4. Model tests for preprocessing consistency, supported classes, evaluation metrics, and safe low-confidence fallback.
5. End-to-end tests for registration → assessment → recommendation → routine/roadmap → progress check-in, plus image/deal/email paths when those features are enabled.

Do not mark a task complete merely because code was generated or an endpoint starts. Completion requires the relevant tests to pass and the task tracker and project memory to be updated. Keep secrets in ignored local environment files; commit only placeholders in `.env.example`.

**## 50.11 Source of Truth and Documentation Maintenance**

The PRD defines product behavior and scope; `ARCHITECTURE.md` defines components and data flow; `TASK.md` tracks implementation status; `MEMORY.md` records decisions, changes, known issues, and next steps. When a decision changes, update the relevant documents in the same work item. Recalculate the task dashboard from actual checkboxes and distinguish endpoint tests from service/unit-test coverage. Use feature branches and pull requests; do not treat a pushed feature branch as merged into `main` until the merge is verified.

**## 50.12 Acceptance Criteria for the First Database Milestone**

The database foundation is ready when:

1. The application connects using the dedicated least-privilege database account, not the database administrator account.
2. Schema changes are reproducible through migrations.
3. Primary keys, foreign keys, uniqueness, nullability, delete behavior, and indexes are defined and tested.
4. Demo data is labelled, source-aware, and safe to reset in a development environment.
5. No credentials are committed, and connection failures do not expose passwords or connection strings.
6. Tests verify that one user cannot read or modify another user's profile, assessments, recommendations, images, routines, progress, or notifications.


**# 49. Final Strategic Direction**



The project should be developed in two parallel dimensions:



**## What We Build Now**



\`\`\` text

Skin

\+

Hair

\+

Scalp

\+

Questionnaire

\+

CNN

\+

Random Forest

\+

Cosine Similarity

\+

Budget

\+

Water Context

\+

Recommendations

\+

Roadmap

\+

Progress

\+

Deal Alerts

\`\`\`



**## What We Build Toward**



\`\`\` text

                 PERSONAL CARE INTELLIGENCE

                           │

      ┌────────────────────┼────────────────────┐

      │                    │                    │

  CARE DOMAINS       PRODUCT INTELLIGENCE   ENVIRONMENT

      │                    │                    │

 Skin/Hair/Scalp       Ingredients          Water

 Body/Oral             Compatibility        Climate

 Fragrance             Existing Routine     Pollution

 Lifestyle             Deals                UV

      │                    │                    │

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

\`\`\`



The long-term objective is therefore not simply to build a product

recommender.



It is to build a **\*\*personal-care intelligence layer around the user\*\***,

where recommendations, routines, environmental context, products,

ingredients, progress, and future AI-agent capabilities work together.
