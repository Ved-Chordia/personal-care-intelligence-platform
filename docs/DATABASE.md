# Personal Care Intelligence Platform — Database Specification

**Document version:** 1.0  
**Status:** Proposed — review before implementation  
**Database:** MySQL (`personal_care_db`)  
**Application access:** dedicated `care_app` account; never use the MySQL root account from Flask.

## 1. Implementation approach

Use the complete logical data model as the long-term target, but implement it in stages. This document defines the first database stage: account/profile data, assessments, the curated product catalogue and ingredient links, regional water context, and recommendation records.

Create and change tables through version-controlled migrations. Do not treat manually run SQL as the permanent source of truth. Before a migration is applied, review it and test it against a development database.

### Stage 1 tables

1. `users`
2. `user_profiles`
3. `assessments`
4. `assessment_concerns`
5. `products`
6. `product_attributes`
7. `ingredients`
8. `product_ingredients`
9. `water_quality`
10. `recommendations`
11. `recommendation_items`

### Later stages (not created in Stage 1)

- `notification_preferences`, `notifications`, `deals`, `product_watchlists`
- `routines`, `routine_steps`, `roadmaps`, `roadmap_tasks`, `progress_checkins`
- `image_analyses` (only when an appropriate, evaluated model and image-handling flow exist)
- `feedback`, `model_versions`, `knowledge_entries`

Do not create unused tables just to make the database look complete. Add each later group with the feature and its migration.

## 2. Shared conventions

- Use InnoDB and `utf8mb4`.
- Use `BIGINT UNSIGNED` auto-increment primary keys for standalone records.
- Use `DATETIME(6)` timestamps stored in UTC. The application is responsible for using UTC consistently.
- Use `DECIMAL`, not floating-point types, for prices and budgets.
- Store normalized email addresses in lowercase and enforce uniqueness.
- Never store plaintext passwords. Store only a password hash produced by a suitable password-hashing library.
- Use explicit foreign keys and indexes.
- Avoid deleting shared catalogue records when a user account is deleted.
- Do not store raw face images in the database. Image storage and retention require a separate privacy-reviewed design.
- Missing data must remain unknown; do not infer product price, ingredient presence, or water-quality values without a recorded source.
- Controlled values such as skin type and concern code should be validated by the application against a documented allowlist.

## 3. Tables and fields

### 3.1 `users`

Purpose: account identity and authentication.

| Field | MySQL type | Rules / purpose |
|---|---|---|
| `id` | `BIGINT UNSIGNED` | Primary key, auto-increment |
| `name` | `VARCHAR(120)` | Required |
| `email` | `VARCHAR(254)` | Required, lowercase-normalized, unique |
| `password_hash` | `VARCHAR(255)` | Required; never plaintext |
| `is_active` | `BOOLEAN` | Required, default `TRUE` |
| `email_verified_at` | `DATETIME(6)` | Nullable; populated only after verification |
| `created_at` | `DATETIME(6)` | Required |
| `updated_at` | `DATETIME(6)` | Required |

Indexes/constraints: primary key on `id`; unique key on `email`.

Deletion: prefer an account-deactivation/deletion workflow. Do not cascade-delete catalogue products or ingredients. When full account deletion is implemented, define how user-linked records are anonymized or removed before enabling it.

### 3.2 `user_profiles`

Purpose: optional care profile attached one-to-one to a user.

| Field | MySQL type | Rules / purpose |
|---|---|---|
| `user_id` | `BIGINT UNSIGNED` | Primary key and FK to `users.id` |
| `age` | `TINYINT UNSIGNED` | Nullable; validate a sensible supported range in the application |
| `skin_type` | `VARCHAR(40)` | Nullable controlled value |
| `hair_type` | `VARCHAR(40)` | Nullable controlled value |
| `scalp_type` | `VARCHAR(40)` | Nullable controlled value |
| `state_code` | `CHAR(2)` | Nullable Indian state/UT code from a documented allowlist |
| `budget_amount` | `DECIMAL(10,2)` | Required, default `0.00`; must be non-negative |
| `budget_currency` | `CHAR(3)` | Required, default `INR` |
| `created_at` | `DATETIME(6)` | Required |
| `updated_at` | `DATETIME(6)` | Required |

Relationship: `users` 1:1 `user_profiles`. FK deletion may cascade to this profile because it is dependent on the account.

Privacy: collect only fields required for a feature. Do not require age or care-type fields if the user does not want to provide them.

### 3.3 `assessments`

Purpose: preserve a user's questionnaire submissions over time.

| Field | MySQL type | Rules / purpose |
|---|---|---|
| `id` | `BIGINT UNSIGNED` | Primary key, auto-increment |
| `user_id` | `BIGINT UNSIGNED` | Required FK to `users.id` |
| `domain` | `VARCHAR(20)` | Required; Stage 1 allowlist: `skin`, `hair`, `scalp` |
| `answers_json` | `JSON` | Required; validated questionnaire answers, no secrets |
| `summary` | `TEXT` | Nullable; concise user-facing summary |
| `created_at` | `DATETIME(6)` | Required |

Indexes: `(user_id, created_at)`, `(user_id, domain, created_at)`.
Deletion: account-linked assessment data must follow the account-deletion policy. Prefer explicit handling rather than accidental cascade deletion of historical records.

### 3.4 `assessment_concerns`

Purpose: structured concern tags associated with an assessment.

| Field | MySQL type | Rules / purpose |
|---|---|---|
| `id` | `BIGINT UNSIGNED` | Primary key, auto-increment |
| `assessment_id` | `BIGINT UNSIGNED` | Required FK to `assessments.id` |
| `domain` | `VARCHAR(20)` | Required; `skin`, `hair`, or `scalp` |
| `concern_code` | `VARCHAR(60)` | Required controlled code, e.g. an application-approved concern identifier |
| `severity` | `VARCHAR(20)` | Nullable; only use documented values |
| `created_at` | `DATETIME(6)` | Required |

Indexes: `(assessment_id)`, `(domain, concern_code)`.
Constraint: consider a unique key on `(assessment_id, domain, concern_code)` to prevent duplicate tags on the same assessment.
Safety: concern labels are user-reported/assessment outputs, not medical diagnoses.

### 3.5 `products`

Purpose: curated catalogue of products eligible for recommendation.

| Field | MySQL type | Rules / purpose |
|---|---|---|
| `id` | `BIGINT UNSIGNED` | Primary key, auto-increment |
| `name` | `VARCHAR(200)` | Required |
| `brand` | `VARCHAR(120)` | Nullable |
| `domain` | `VARCHAR(20)` | Required; `skin`, `hair`, or `scalp` |
| `category` | `VARCHAR(80)` | Required controlled category |
| `description` | `TEXT` | Nullable |
| `price_amount` | `DECIMAL(10,2)` | Nullable; never substitute zero for unknown price |
| `price_currency` | `CHAR(3)` | Nullable; normally `INR` when price is known |
| `product_url` | `VARCHAR(2048)` | Nullable |
| `marketplace` | `VARCHAR(60)` | Nullable |
| `source_name` | `VARCHAR(120)` | Required for curated records |
| `source_url` | `VARCHAR(2048)` | Nullable |
| `availability_status` | `VARCHAR(20)` | Required; allowlist such as `unknown`, `available`, `unavailable` |
| `last_verified_at` | `DATETIME(6)` | Nullable; last time product details were checked |
| `is_active` | `BOOLEAN` | Required, default `TRUE` |
| `created_at` | `DATETIME(6)` | Required |
| `updated_at` | `DATETIME(6)` | Required |

Indexes: `(domain, category, is_active)`, `(brand)`, and a suitable index for active catalogue filtering.
Data quality rules:
- A product with unknown price must not be described as meeting a price ceiling.
- An absent ingredient list is unknown, not proof that an ingredient is absent.
- Record source/provenance and re-verify product links, prices, and availability.
- Do not fabricate products or product URLs.

### 3.6 `product_attributes`

Purpose: flexible, structured attributes used by deterministic filters and similarity matching.

| Field | MySQL type | Rules / purpose |
|---|---|---|
| `id` | `BIGINT UNSIGNED` | Primary key, auto-increment |
| `product_id` | `BIGINT UNSIGNED` | Required FK to `products.id` |
| `attribute_name` | `VARCHAR(80)` | Required normalized key |
| `attribute_value` | `VARCHAR(255)` | Required normalized value |
| `source_name` | `VARCHAR(120)` | Nullable provenance |
| `is_verified` | `BOOLEAN` | Required, default `FALSE` |
| `created_at` | `DATETIME(6)` | Required |

Indexes: `(product_id)`, `(attribute_name, attribute_value)`.
Constraint: unique `(product_id, attribute_name, attribute_value)` if duplicate identical attributes are not useful.
Use a documented vocabulary for attributes that drive recommendations. Do not treat unverified marketing language as established evidence.

### 3.7 `ingredients`

Purpose: canonical ingredient reference records.

| Field | MySQL type | Rules / purpose |
|---|---|---|
| `id` | `BIGINT UNSIGNED` | Primary key, auto-increment |
| `canonical_name` | `VARCHAR(160)` | Required, normalized, unique |
| `description` | `TEXT` | Nullable, reviewed explanation |
| `source_name` | `VARCHAR(120)` | Nullable source/provenance |
| `source_url` | `VARCHAR(2048)` | Nullable |
| `review_status` | `VARCHAR(20)` | Required; e.g. `unreviewed`, `reviewed` |
| `created_at` | `DATETIME(6)` | Required |
| `updated_at` | `DATETIME(6)` | Required |

Constraint: unique key on `canonical_name`.
Safety: ingredient information must not make unsupported medical claims or imply guaranteed outcomes.

### 3.8 `product_ingredients`

Purpose: many-to-many product/ingredient mapping, including verification metadata.

| Field | MySQL type | Rules / purpose |
|---|---|---|
| `product_id` | `BIGINT UNSIGNED` | Required FK to `products.id` |
| `ingredient_id` | `BIGINT UNSIGNED` | Required FK to `ingredients.id` |
| `source_name` | `VARCHAR(120)` | Nullable provenance for this mapping |
| `source_url` | `VARCHAR(2048)` | Nullable |
| `is_verified` | `BOOLEAN` | Required, default `FALSE` |
| `created_at` | `DATETIME(6)` | Required |

Primary key: `(product_id, ingredient_id)`.
Indexes: `(ingredient_id)`.
Deletion: cascade deletion of a mapping when its product is removed; do not cascade-delete a canonical ingredient merely because a product mapping is removed.

### 3.9 `water_quality`

Purpose: sourced regional water context. Stage 1 uses state/UT-level context only; it is not a claim about a user's exact tap water.

| Field | MySQL type | Rules / purpose |
|---|---|---|
| `id` | `BIGINT UNSIGNED` | Primary key, auto-increment |
| `state_code` | `CHAR(2)` | Required Indian state/UT code |
| `metric` | `VARCHAR(40)` | Required controlled metric, e.g. `hardness` |
| `value` | `DECIMAL(12,4)` | Nullable when source provides no numeric value |
| `unit` | `VARCHAR(30)` | Nullable but required when a numeric value exists |
| `data_level` | `VARCHAR(20)` | Required; Stage 1 value `state` |
| `measurement_type` | `VARCHAR(20)` | Required; e.g. `measured`, `reported`, `estimated` |
| `source_name` | `VARCHAR(160)` | Required |
| `source_url` | `VARCHAR(2048)` | Nullable |
| `observed_at` | `DATETIME(6)` | Nullable if source has no observation date |
| `effective_from` | `DATE` | Nullable |
| `effective_to` | `DATE` | Nullable |
| `uncertainty_note` | `TEXT` | Nullable explanation of limitations |
| `created_at` | `DATETIME(6)` | Required |
| `updated_at` | `DATETIME(6)` | Required |

Indexes: `(state_code, metric, effective_from)`.
Do not invent missing values. If data is estimated or regional, clearly label it as such in the UI. A state-level value is contextual guidance, not a precise household measurement.

### 3.10 `recommendations`

Purpose: record a recommendation result and the assessment/profile context used to create it.

| Field | MySQL type | Rules / purpose |
|---|---|---|
| `id` | `BIGINT UNSIGNED` | Primary key, auto-increment |
| `user_id` | `BIGINT UNSIGNED` | Required FK to `users.id` |
| `assessment_id` | `BIGINT UNSIGNED` | Nullable FK to `assessments.id` |
| `domain` | `VARCHAR(20)` | Required; `skin`, `hair`, or `scalp` |
| `budget_amount` | `DECIMAL(10,2)` | Required; budget snapshot at generation time |
| `budget_currency` | `CHAR(3)` | Required, default `INR` |
| `method` | `VARCHAR(40)` | Required, e.g. `rules`, `cosine_similarity`, or a documented combination |
| `explanation` | `TEXT` | Required user-facing explanation |
| `created_at` | `DATETIME(6)` | Required |

Indexes: `(user_id, created_at)`, `(assessment_id)`.
The `assessment_id` must belong to the same user; enforce this in the service layer or with a stronger relational design if needed. Preserve enough context to explain a historical result.

### 3.11 `recommendation_items`

Purpose: ordered product results within a recommendation set.

| Field | MySQL type | Rules / purpose |
|---|---|---|
| `id` | `BIGINT UNSIGNED` | Primary key, auto-increment |
| `recommendation_id` | `BIGINT UNSIGNED` | Required FK to `recommendations.id` |
| `product_id` | `BIGINT UNSIGNED` | Required FK to `products.id` |
| `rank` | `SMALLINT UNSIGNED` | Required, starting at 1 |
| `score` | `DECIMAL(8,5)` | Nullable; score definition must be documented |
| `reason` | `TEXT` | Required explanation for this item |
| `price_at_recommendation` | `DECIMAL(10,2)` | Nullable price snapshot |
| `currency_at_recommendation` | `CHAR(3)` | Nullable currency snapshot |
| `created_at` | `DATETIME(6)` | Required |

Indexes: `(recommendation_id, rank)`, `(product_id)`.
Constraint: unique `(recommendation_id, rank)`.
Budget enforcement must happen before an item is inserted. A product with unknown price cannot be claimed to fit a strict budget. The saved price is a historical snapshot, not a guarantee of current price.

## 4. Relationship overview

- `users` 1:1 `user_profiles`
- `users` 1:N `assessments`
- `assessments` 1:N `assessment_concerns`
- `users` 1:N `recommendations`
- `assessments` 1:N `recommendations` (optional assessment link)
- `recommendations` 1:N `recommendation_items`
- `products` 1:N `product_attributes`
- `products` N:M `ingredients` through `product_ingredients`
- `products` 1:N `recommendation_items`
- `water_quality` is a regional reference dataset and is not owned by a user

## 5. Important application-level invariants

1. **Authentication:** use a tested password-hashing implementation; validate and normalize email; add CSRF protection, login throttling, secure session settings, and authorization before exposing account routes.
2. **Ownership:** every user-linked read/write must verify that the current user owns the requested record.
3. **Budget:** budget `0.00` means the free-guidance path; it does not mean inventing products or unverified home remedies. For paid products, require a known price and apply a strict ceiling where that is the stated rule.
4. **Evidence:** preserve product, ingredient, and water-data provenance. Unknown values remain unknown.
5. **Care safety:** this platform is not a medical diagnosis service. Use conservative guidance and advise professional care for severe, worsening, or persistent concerns.
6. **Image privacy:** no raw image storage is included in this stage. Add image analysis only after the dataset, model evaluation, consent, retention, and deletion flow are defined.
7. **Historical results:** recommendation items store rank, explanation, and price snapshot so later catalogue updates do not silently rewrite old results.
8. **Deletion:** define account deletion/anonymization before launch; never allow deletion of one user's account to remove shared products or ingredients.
9. **Validation:** use database constraints for structural rules and service-layer validation for controlled values and cross-record business rules.
10. **Migrations:** all schema changes must be reviewed, versioned, and tested.

## 6. Proposed build sequence

1. Add this file as `docs/DATABASE.md` and review it.
2. Add database configuration through environment variables; keep secrets in ignored `.env`, never commit them.
3. Add Flask-SQLAlchemy and Flask-Migrate integration.
4. Implement the first group of ORM models and relationships.
5. Generate and inspect the initial migration before applying it.
6. Apply it to `personal_care_db` using the dedicated `care_app` account.
7. Add schema tests and a small, clearly sourced demo dataset.
8. Commit the changes on `feature/database-schema`, push, and open a pull request for review.

**Review note:** This is a proposed implementation specification. Confirm the controlled values, account-deletion policy, and exact water-quality source before loading production-like data.
