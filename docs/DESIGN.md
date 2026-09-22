# DESIGN.md
## Personal Care Intelligence Platform — Design System & UI Rules

**Version:** 1.0  
**Purpose:** This document is the authoritative visual and interaction design system for the Personal Care Intelligence Platform.

The AI must read this file before creating or modifying any user-facing interface.

---

# 1. Design Vision

The product should feel like a **premium personal-care intelligence platform**, not a generic AI chatbot, e-commerce marketplace, or medical dashboard.

The visual personality should communicate:

- Calm
- Intelligent
- Modern
- Trustworthy
- Personal
- Clean
- Premium
- Human
- Science-informed without feeling clinical

The interface should make personal care feel **simple and understandable**, even though the underlying platform is technically sophisticated.

---

# 2. Core Design Principles

## 2.1 Clarity Over Decoration

Every visual element must serve a purpose.

Do not add:
- Decorative gradients without meaning
- Excessive glassmorphism
- Unnecessary animations
- Random illustrations
- Decorative cards everywhere
- Excessive shadows

A beautiful interface that is difficult to use is considered a design failure.

---

## 2.2 Calm, Not Clinical

The product deals with personal care and AI analysis.

Avoid making it look like:
- A hospital dashboard
- A medical diagnostic system
- A laboratory report

Use a warm, wellness-oriented visual language while maintaining credibility.

---

## 2.3 Intelligence Without Intimidation

The platform contains ML, image analysis, recommendation engines, environmental intelligence, and future agentic capabilities.

The UI should expose the **result and reasoning**, not overwhelm users with technical implementation details.

Prefer:

> “We recommended this because it matches your profile and budget.”

Instead of:

> “Cosine similarity score: 0.87.”

Technical information can exist in advanced/details views.

---

## 2.4 Personalization Should Be Visible

The user should feel that the interface belongs to them.

Use:
- Their name
- Their current goals
- Their routine
- Their progress
- Their environment
- Their budget
- Their preferences

Personalization should improve usefulness, not become visual clutter.

---

## 2.5 Progressive Disclosure

Do not show every piece of information at once.

Primary view:
- Important result
- Important action
- Short explanation

Secondary view:
- Details
- Ingredients
- Scores
- Technical information
- Sources
- Additional reasoning

Use accordions, expandable sections, drawers, and modal details where appropriate.

---

# 3. Design Language

The design language should combine:

```text
Premium Wellness
        +
Modern SaaS
        +
Soft Scientific Intelligence
```

It should feel more sophisticated than a basic Bootstrap template while remaining practical to implement with HTML/CSS/JavaScript.

---

# 4. Color System

Use a restrained palette.

## 4.1 Primary Palette

### Deep Forest
```text
Primary: #173F35
```

Use for:
- Primary buttons
- Important headings
- Navigation emphasis
- Brand elements
- Selected states

### Sage
```text
Secondary: #6F8F82
```

Use for:
- Secondary actions
- Supporting accents
- Progress indicators
- Tags

### Soft Sage
```text
Accent: #DDE9E2
```

Use for:
- Soft backgrounds
- Selected cards
- Informational surfaces
- Subtle highlights

---

# 5. Neutral Palette

### Background
```text
#F7F7F4
```

Primary application background.

### Surface
```text
#FFFFFF
```

Cards, modals, panels, forms.

### Surface Muted
```text
#F0F1ED
```

Secondary surfaces and grouped sections.

### Border
```text
#DDE1DC
```

Borders and dividers.

### Text Primary
```text
#17211E
```

Main text and headings.

### Text Secondary
```text
#5F6B66
```

Supporting text.

### Text Muted
```text
#87918C
```

Metadata and low-priority information.

---

# 6. Semantic Colors

Use semantic colors consistently.

### Success
```text
#3F7D5A
```

### Warning
```text
#B9853B
```

### Error
```text
#B85C5C
```

### Information
```text
#557C91
```

Semantic colors should communicate meaning rather than decoration.

Do not use red simply because it looks visually attractive.

---

# 7. Color Usage Rules

Use approximately:

```text
70% Neutral surfaces/backgrounds
20% Primary/secondary brand colors
10% Accent/semantic colors
```

Do not use every palette color on every page.

Primary brand color should remain recognizable throughout the product.

---

# 8. Dark Mode

Dark mode may be supported later.

If implemented, do not simply invert colors.

Create a dedicated dark theme with:

- Dark background
- Elevated dark surfaces
- Reduced border contrast
- Accessible text contrast
- Adjusted semantic colors

The light theme remains the default MVP theme unless explicitly changed.

---

# 9. Typography

## 9.1 Primary Font

Preferred:

**Inter**

Fallback:

```text
Inter, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif
```

Use one primary typeface throughout the product.

Do not introduce multiple decorative fonts.

---

# 10. Typography Scale

Use a consistent hierarchy.

### Display
```text
48–56px
Weight: 700
Line-height: 1.1
```

Use for:
- Landing page hero
- Major product statements

### H1
```text
36–40px
Weight: 700
Line-height: 1.15
```

### H2
```text
28–32px
Weight: 650–700
Line-height: 1.2
```

### H3
```text
20–24px
Weight: 600
Line-height: 1.3
```

### Body Large
```text
17–18px
Weight: 400
Line-height: 1.6
```

### Body
```text
15–16px
Weight: 400
Line-height: 1.55
```

### Small
```text
13–14px
Weight: 400–500
Line-height: 1.4
```

### Caption
```text
12px
Weight: 500
Line-height: 1.35
```

Avoid excessive use of uppercase text.

---

# 11. Typography Rules

Use typography to establish hierarchy rather than excessive colors.

Recommended hierarchy:

```text
Page title
    ↓
Section title
    ↓
Card title
    ↓
Body content
    ↓
Supporting metadata
```

Do not use bold text everywhere.

---

# 12. Spacing System

Use an 8px base spacing system.

```text
4px   → micro spacing
8px   → compact spacing
12px  → small spacing
16px  → default spacing
24px  → component spacing
32px  → section spacing
48px  → major section spacing
64px  → page section spacing
80px+ → hero/large composition spacing
```

Avoid arbitrary spacing values unless necessary.

---

# 13. Layout System

Use a responsive container.

Recommended maximum content width:

```text
1200–1280px
```

Desktop:

```text
12-column grid
```

Tablet:

```text
8-column grid
```

Mobile:

```text
4-column grid
```

Use generous whitespace.

Do not fill every available pixel.

---

# 14. Border Radius

Use a consistent radius system.

```text
Small: 8px
Medium: 12px
Large: 16px
XL: 24px
Pill: 999px
```

Recommended defaults:

- Inputs: 10–12px
- Buttons: 10–12px
- Cards: 16px
- Large panels: 20–24px
- Tags: pill radius

Avoid mixing many unrelated radius values.

---

# 15. Shadows

Use shadows subtly.

Default card shadow:

```text
0 4px 20px rgba(23, 63, 53, 0.06)
```

Elevated modal:

```text
0 16px 50px rgba(23, 63, 53, 0.14)
```

Do not use heavy shadows on every component.

Flat surfaces with borders are preferred for secondary cards.

---

# 16. Buttons

Buttons must communicate hierarchy.

## Primary Button

Use for the most important action.

Example:

```text
Analyze My Skin
Build My Routine
View Recommendations
```

Style:
- Deep Forest background
- White text
- Medium/large radius
- Strong but subtle hover state

## Secondary Button

Use for supporting actions.

Style:
- Transparent or white background
- Border
- Primary text

## Ghost Button

Use for low-priority actions.

No strong container.

## Destructive Button

Use only for destructive actions.

Use semantic error color.

Do not use primary styling for destructive actions.

---

# 17. Button Rules

Buttons should:

- Have clear action labels.
- Avoid vague text such as “Click Here.”
- Provide hover/focus states.
- Provide disabled states.
- Show loading state for async operations.

Example:

```text
Analyze Image
```

Loading:

```text
Analyzing...
```

Do not allow repeated clicks to trigger duplicate requests.

---

# 18. Form Design

Forms should feel approachable.

Use:

```text
Label
Helper text (if needed)
Input
Validation message
```

Do not rely only on placeholders as labels.

Inputs should have:
- Clear borders
- Visible focus state
- Adequate height
- Comfortable padding

Recommended input height:

```text
44–48px
```

---

# 19. Cards

Cards are a major component of the platform.

Use cards for:

- Recommendations
- Products
- Routine steps
- Progress
- Environment information
- Assessments
- Roadmap phases

Do not put every piece of information inside a card.

A card should represent one coherent concept.

---

# 20. Product Card

A product card should contain:

```text
Product image
Brand
Product name
Category
Price
Relevant compatibility/attribute
Reason for recommendation
Primary action
Optional secondary action
```

Example hierarchy:

```text
[Product Image]

Brand
Product Name

₹799

✓ Matches your profile
✓ Within your budget

[View Product]
```

Avoid turning the UI into an aggressive shopping marketplace.

The recommendation reason should remain prominent.

---

# 21. Recommendation Card

Recommendation cards should communicate:

1. What is recommended
2. Why it is recommended
3. What the user should do

Example:

```text
Recommended for you

Gentle Cleanser

Matches your selected profile
Fits your ₹1,000 routine budget
Works with your current routine

Why this recommendation?
[View reasoning]
```

---

# 22. Assessment UI

The assessment should feel like a guided conversation rather than a long form.

Prefer:

```text
Question 3 of 8

What is your main concern?

[Acne]
[Dryness]
[Oiliness]
[Texture]
[Other]

                    Continue →
```

Use progress indicators.

Do not overwhelm users with all questions on one page.

---

# 23. Image Upload UI

The upload experience should clearly explain what is needed.

Example:

```text
Analyze your skin

Upload a clear, well-lit image.

[ Upload Image ]

For better results:
• Use natural or balanced lighting
• Avoid heavy filters
• Keep the relevant area visible
```

Provide:
- Drag/drop on desktop where practical
- Camera/upload on mobile
- Preview
- Remove/retry option
- Upload progress
- Error state

---

# 24. AI Analysis Result

Analysis results should feel informative rather than alarming.

Structure:

```text
Your analysis

Possible observation
Confidence: 72%

What this may mean
Short explanation

What you can do
Actionable guidance

[Build My Routine]
```

Avoid presenting uncertain observations as diagnoses.

---

# 25. Dashboard

The dashboard should answer:

> “What should I know and do today?”

Recommended hierarchy:

```text
Greeting
↓
Today's focus
↓
Current routine
↓
Progress
↓
Recommendations
↓
Environment
↓
Deals / optional content
```

Do not overload the dashboard with every feature.

---

# 26. Navigation

Recommended primary navigation:

```text
Home
Discover
Routine
Progress
Profile
```

Optional contextual navigation:

```text
Recommendations
Product Checker
Deals
Assistant
```

Desktop may use a sidebar or top navigation.

Mobile should use a bottom navigation for primary destinations where appropriate.

---

# 27. Navigation Rules

Navigation should remain stable.

Do not move core destinations between pages.

The active destination must be visually obvious.

Avoid excessive nested navigation.

---

# 28. Progress UI

Progress should feel encouraging, not judgmental.

Use:

- Progress bars
- Timeline
- Streaks where meaningful
- Completion indicators
- Before/after comparisons where appropriate
- Milestones

Avoid gamification that pressures the user unnecessarily.

---

# 29. Roadmap UI

Present the roadmap as a visual journey.

Example:

```text
01  Understand
 │
02  Build Foundation
 │
03  Maintain
 │
04  Review Progress
 │
05  Adjust
```

Each phase can expand into:

- Goal
- Actions
- Routine
- Check-in
- Progress

---

# 30. Routine UI

A routine should be visually scannable.

Example:

```text
Morning

01  Cleanse
02  Treat
03  Moisturize
04  Protect
```

Each step can display:

```text
Product
Amount
Frequency
Instructions
```

Use checkboxes or completion controls carefully.

---

# 31. Environment Card

Environmental intelligence should be understandable.

Example:

```text
Your environment

Water hardness
Moderate

Humidity
68%

Today's context
Warm + humid

Why it matters
Short explanation
```

Do not expose raw environmental data without context.

---

# 32. Ingredient UI

Ingredient information should prioritize understanding.

Example:

```text
Niacinamide

What it does
Supports skin barrier and helps with...

Found in
3 products in your routine

Routine note
You may already be using this ingredient.
```

Avoid overwhelming users with technical ingredient databases by default.

---

# 33. Product Comparison UI

Comparison should focus on meaningful differences.

Use:

| Attribute | Product A | Product B |
|---|---|---|
| Price | ₹... | ₹... |
| Category | ... | ... |
| Key ingredients | ... | ... |
| Compatibility | ... | ... |
| Routine role | ... | ... |

Highlight differences, not arbitrary scores.

---

# 34. Chat Interface

The assistant should feel integrated into the platform rather than like a generic messaging app.

Use:

```text
Assistant message
User message
Suggested action
Tool/result card
```

Allow structured cards inside conversations when useful.

Example:

```text
I found 3 products that match your routine.

[Product Card]
[Product Card]
[Product Card]
```

The chatbot should be able to hand users into the relevant product/routine/progress UI.

---

# 35. Notifications

Notifications should be useful and restrained.

Use for:
- Routine reminders
- Progress check-ins
- Relevant deal alerts
- Important account events

Avoid:
- Excessive promotional notifications
- Repeated reminders
- Notifications without clear value

Users should eventually have notification controls.

---

# 36. Empty States

Every major page needs an intentional empty state.

Bad:

```text
No data.
```

Better:

```text
Your routine isn't set up yet.

Build a simple routine based on your goals.

[Build My Routine]
```

Every empty state should answer:

1. What is missing?
2. Why does it matter?
3. What can I do next?

---

# 37. Loading States

Use skeletons or meaningful loading states.

Avoid blank screens.

Examples:

```text
Analyzing your image...
Finding compatible products...
Building your routine...
Loading progress...
```

Do not imply that a result exists before it is actually available.

---

# 38. Error States

Errors should be human-readable.

Example:

```text
We couldn't analyze that image.

Try uploading a clearer image with better lighting.

[Try Again]
```

Avoid raw technical messages.

---

# 39. Accessibility

The interface must support:

- Keyboard navigation
- Visible focus states
- Semantic HTML
- Proper labels
- Alt text for meaningful images
- Sufficient color contrast
- Accessible buttons
- Accessible form errors

Do not communicate meaning through color alone.

Example:

Bad:
```text
Red = error
```

Better:
```text
Error icon + text + red semantic styling
```

---

# 40. Responsive Design

Design mobile-first.

Minimum target considerations:

```text
Mobile
Tablet
Desktop
Large desktop
```

Do not simply shrink the desktop interface.

On mobile:
- Stack cards
- Simplify navigation
- Reduce secondary information
- Maintain comfortable touch targets
- Preserve important actions

Recommended minimum touch target:

```text
44 × 44px
```

---

# 41. Motion and Animation

Motion should communicate:

- State change
- Navigation
- Loading
- Feedback
- Hierarchy

Avoid:
- Constant floating elements
- Excessive parallax
- Long transitions
- Distracting animations

Recommended transition range:

```text
150–250ms
```

Use easing that feels natural.

Respect reduced-motion preferences.

---

# 42. Icons

Use one consistent icon library.

Recommended:

**Lucide Icons**

Do not mix multiple unrelated icon styles.

Icons should support labels rather than replace important labels.

---

# 43. Images and Photography

Photography should feel:

- Natural
- Clean
- High quality
- Human
- Warm
- Authentic

Avoid excessive stock-photo aesthetics.

Do not use AI-generated people as product/user imagery unless explicitly required.

Product images should maintain consistent proportions.

---

# 44. Data Visualization

Use simple visualizations.

Appropriate:
- Progress bars
- Timelines
- Simple line charts
- Completion charts
- Trend indicators

Avoid:
- 3D charts
- Decorative graphs
- Excessive dashboards
- Charts without interpretation

Every chart should answer a user question.

---

# 45. Design Tokens

Centralize visual constants using CSS variables.

Example:

```css
:root {
  --color-primary: #173F35;
  --color-secondary: #6F8F82;
  --color-accent: #DDE9E2;

  --color-bg: #F7F7F4;
  --color-surface: #FFFFFF;
  --color-surface-muted: #F0F1ED;
  --color-border: #DDE1DC;

  --color-text: #17211E;
  --color-text-secondary: #5F6B66;
  --color-text-muted: #87918C;

  --color-success: #3F7D5A;
  --color-warning: #B9853B;
  --color-error: #B85C5C;
  --color-info: #557C91;

  --radius-sm: 8px;
  --radius-md: 12px;
  --radius-lg: 16px;
  --radius-xl: 24px;
  --radius-pill: 999px;

  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-5: 24px;
  --space-6: 32px;
  --space-7: 48px;
  --space-8: 64px;
}
```

Do not hard-code repeated visual values throughout dozens of files.

---

# 46. Component System

Create reusable components rather than duplicating UI.

Core component categories:

```text
Buttons
Inputs
Selects
Checkboxes
Radio groups
Cards
Badges
Alerts
Modals
Dropdowns
Navigation
Tabs
Progress indicators
Timeline
Product cards
Recommendation cards
Routine steps
Charts
Chat messages
Upload areas
Empty states
Loading states
```

Reusable components should have consistent:
- Spacing
- Typography
- Radius
- States
- Accessibility behavior

---

# 47. Component State Rules

Interactive components should account for:

```text
Default
Hover
Focus
Active
Disabled
Loading
Success
Error
```

Do not design only the happy state.

---

# 48. Design File Organization

Keep styling modular where practical.

Recommended:

```text
static/
├── css/
│   ├── style.css
│   ├── variables.css
│   ├── components.css
│   ├── layout.css
│   ├── dashboard.css
│   ├── chatbot.css
│   └── responsive.css
│
├── js/
└── images/
```

If the project remains small, some files may be combined, but design tokens should remain easy to locate.

---

# 49. Design QA Checklist

Before considering a page complete:

- [ ] Layout is responsive
- [ ] Typography hierarchy is clear
- [ ] Color palette is consistent
- [ ] Spacing follows the system
- [ ] Buttons have all necessary states
- [ ] Forms have validation states
- [ ] Loading state exists
- [ ] Error state exists
- [ ] Empty state exists
- [ ] Accessibility basics are satisfied
- [ ] Mobile layout has been checked
- [ ] No unnecessary visual decoration
- [ ] No inconsistent component styles
- [ ] Primary user action is obvious

---

# 50. Final Design Rule

The platform should feel like:

> **A calm, intelligent personal-care companion that happens to be powered by sophisticated AI.**

It should never feel like:

> **A generic AI wrapper with a collection of cards and buttons.**

Every design decision should make the product easier to understand, easier to trust, and easier to use.
