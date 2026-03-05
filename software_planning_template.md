---
editor_options: 
  markdown: 
    wrap: 72
---

# Software Planning Template

> Fill this out *before* writing any code. The goal is clarity, not
> completeness — short honest answers beat long vague ones.

------------------------------------------------------------------------

## 1. 🎯 Problem Definition

*Write 2–3 sentences in plain English. No tech jargon. If you can't, you
need more clarity first.*

**Problem:** \> [What is currently happening manually/badly?]

The SMRB chairperson manually copies data from Excel score reports and
PDF critiques into the discussion template. This is tedious and competes
with the user's primary responsibility of scribe and facilitator.

**Solution:** \> [What will the software do, in one sentence?]

The software should extract the key information (individual proposal
critiques & chair scores) and return a populated discussion word
document.

**Success looks like:** \> [Describe a user running it successfully.
What do they do? What do they get?]

First, the user should be able to upload an excel file containing the
grant ids, PI's name, and three reviewer scores. Second, the user
uploads a concatenated PDF document which contains the critiques
(strength/weakness) for each grant proposal. Success is achieved once
the user receives a folder that contains a populated chair notes
document with grant details and critiques.

------------------------------------------------------------------------

## 2. 👤 Users & Context

*Who is this for, and what constraints does their world impose?*

| Question                           | Answer |
|------------------------------------|--------|
| Who runs this?                     |        |
| Technical level?                   |        |
| Operating system / environment?    |        |
| How often is it used?              |        |
| Are inputs consistent or variable? |        |
| What's the cost of failure?        |        |

------------------------------------------------------------------------

## 3. 📥 Inputs & Outputs

### Inputs

*For each input, be specific about format, source, and reliability.*

| Input | Format | Source | Reliability / Gotchas |
|-------|--------|--------|-----------------------|
|       |        |        |                       |
|       |        |        |                       |

### Outputs

*What exactly does the software produce?*

| Output | Format | Consumer | Notes |
|--------|--------|----------|-------|
|        |        |          |       |

------------------------------------------------------------------------

## 4. 🧩 Component Breakdown

*Decompose into independent units. Each should have one job, describable
in one sentence.*

```         
[Input A] ──┐
            ├──▶ [Component 1: Parse] ──▶ [Data Model] ──▶ [Component 2: Transform] ──▶ [Component 3: Write] ──▶ [Output]
[Input B] ──┘
```

| Component | Job (one sentence) | Input | Output | Hard parts? |
|-----------|--------------------|-------|--------|-------------|
|           |                    |       |        |             |
|           |                    |       |        |             |
|           |                    |       |        |             |

------------------------------------------------------------------------

## 5. 🧱 Data Model

*Design the shared data structure that flows between components. This is
the contract.*

``` python
# What does the data look like "in the middle"?
# Define it here before writing any parsing or output logic.

@dataclass
class YourDataModel:
    field_one: str
    field_two: int
    field_three: dict   # describe structure in a comment
```

**Key design questions:** - [ ] Does every component agree on this
structure? - [ ] Are optional fields marked as such? - [ ] Have you
validated this against real sample data?

------------------------------------------------------------------------

## 6. 🚧 Risks & Edge Cases

*List what could go wrong. For each, decide your strategy.*

| Risk | Likelihood       | Strategy                                     |
|------|------------------|----------------------------------------------|
|      | Low / Med / High | Handle gracefully / Warn user / Out of scope |
|      |                  |                                              |
|      |                  |                                              |

------------------------------------------------------------------------

## 7. 🗓️ Build Order

*What do you build first? Rule: start with the hardest/riskiest part,
not the easiest.*

**Prototype goal:** [What's the smallest thing you can build to prove
the core idea works?]

| Phase         | What you build | Why this order                  |
|---------------|----------------|---------------------------------|
| 1 — Spike     |                | De-risk the hardest part        |
| 2 — Core      |                | Build the happy path end-to-end |
| 3 — Hardening |                | Handle edge cases, errors, UX   |
| 4 — Polish    |                | Docs, packaging, hand-off       |

------------------------------------------------------------------------

## 8. 📋 Open Questions

*Things you don't know yet that could change the design. Resolve before
building.*

-   [ ] Question 1
-   [ ] Question 2
-   [ ] Question 3

------------------------------------------------------------------------

## 9. 🔭 Out of Scope

*Explicitly state what this version does NOT do. This prevents scope
creep.*

-   Not doing: ...
-   Not doing: ...
-   Future consideration: ...

------------------------------------------------------------------------

*Template by Nick — adapted from real project planning practice.*
