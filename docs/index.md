# Testing Skills

Portable testing skills for SDETs, QA engineers, and test engineers: helping you write, review, and run tests that catch real (even physical) cases.

---

## Why these skills exist

Agents don't have testing taste.

I've seen agents write tests that pass today but assert the wrong thing — checking a generic status string when a dedicated cycle index exists, sleeping blindly instead of polling a condition, asserting an LED the harness can't read, or hiding three literal steps behind a wrapper keyword so the log becomes unreadable. These small compromises compound into suites that are green but meaningless.

These skills encode the judgment that separates a test suite that *looks* correct from one that *is* correct. They are a side-effect of years of hardware-in-the-loop validation on embedded appliances — where you cannot mock the actuator, the sensor, or the mains, and where a reset in teardown erases the only evidence you had.

AI doesn't replace testing expertise; it amplifies what you can get out of it. So learn to test. It's extremely valuable.

---

## The skill workflow

The skills compose in a fixed order:

```mermaid
graph LR
    A[break-the-box] --> B[bdd-craft]
    B --> C[rf-tests]
    C --> D[rf-runs]
    B -.-> E[test-taste]
    C -.-> E
    D -.-> E
```

| Skill | Role | Output |
|-------|------|--------|
| **break-the-box** | Design adversarial black-box test cases, boundary matrices, and exploratory charters | `01_brief.md` — state×event matrix, boundaries, timing windows, ranked gaps |
| **bdd-craft** | Turn specs into executable Given/When/Then scenarios | `02_scenarios.md` — reviewed scenarios with literal steps, bounded outcomes, traceability |
| **rf-tests** | Write, refactor, and review Robot Framework suites | `03_suite.robot` — self-contained, literal, guarded teardown, dry-run clean |
| **rf-keywords** | Design and review Robot Framework keyword libraries | Python library with typed args, readable failures, no pass-through wrappers |
| **rf-runs** | Run suites, select subsets, diagnose failures | Run report with product/test/harness triage |
| **test-taste** | Apply high-craft judgment when writing, refactoring, or reviewing tests | `04_review.md` — findings table with file:line, concrete rewrite, principle violated |

---

## Quick start

### Install

**Claude Code / OpenCode:**
```bash
# Copy the skills folder into your project or ~/.opencode/skill/
cp -r skills ~/.opencode/skill/testing-skills
```

**Any agent:** Load the `SKILL.md` directly as context:
```
"Follow skills/test-taste/SKILL.md and audit this suite."
```

### Use a skill

```bash
# In your agent, load the skill and apply it
"Use break-the-box to build a coverage brief for <feature>. Here is the spec: <paste>."
```

---

## The deliverable: a Test Case Pack

Every skill emits one artifact. Together they form a pack — same shape, every feature, every team:

```
<feature>/
├── 01_brief.md        coverage matrix, risks, boundaries, ranked gaps   (break-the-box)
├── 02_scenarios.md    reviewed Given/When/Then, one per behavior        (bdd-craft)
├── 03_suite.robot     the executable suite                              (rf-tests)
├── 04_review.md       findings with file:line and rewrites              (test-taste)
└── results/           output.xml + run report                           (rf-runs)
```

Every artifact starts with the same header:

```yaml
---
pack: CHECKOUT
artifact: scenarios        # brief | scenarios | suite | review | run
feature: Apply a discount code
ticket: STORY-123
owner_skill: bdd-craft
status: draft              # draft -> reviewed -> implemented -> verified | blocked
oracle: total equals the discounted price
evidence: post-submit total read before teardown
updated: 2026-01-15
---
```

Same fields, same status vocabulary, every time. A reviewer opens `01` to judge coverage, `02` to judge intent, `03` to judge implementation, `04` to judge quality.

---

## Get started

- [Browse the skills](skills/index.md) — each skill's judgment, rules, and output contract
- [See a worked example](examples/pack-overview.md) — a full test case pack from brief to run report
- [Follow a recipe](recipes.md) — end-to-end flows with exact prompts

---

## Stay tuned

Watch the repository for new skills and improvements.