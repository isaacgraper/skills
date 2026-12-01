# Skills Overview

Each skill is self-contained: `SKILL.md` holds the judgment, `assets/` holds the template it hands back, `references/` holds detail loaded only when needed. No skill depends on a specific product, vendor, or repository.

---

## Skill catalog

| Skill | When to use it | What you get |
|-------|----------------|--------------|
| [Break the Box](break-the-box.md) | Deriving test cases from a spec without reading implementation. Hunting coverage gaps. | `01_brief.md` — state×event matrix, boundaries, timing windows, ranked gaps |
| [BDD Craft](bdd-craft.md) | Turning a story, spec, or manual procedure into executable `Given/When/Then` scenarios. | `02_scenarios.md` — reviewed scenarios with literal steps, bounded outcomes, traceability |
| [RF Tests](rf-tests.md) | Writing, refactoring, or reviewing a Robot Framework `.robot` suite. | `03_suite.robot` — self-contained, literal, guarded teardown, dry-run clean |
| [RF Keywords](rf-keywords.md) | Building a keyword library or custom Python keyword. | Python library with typed args, readable failures, no pass-through wrappers |
| [RF Runs](rf-runs.md) | Running suites, selecting subsets, diagnosing why a run failed. | Run report with product/test/harness triage |
| [Test Taste](test-taste.md) | Auditing an existing suite, choosing a layer, picking an oracle, deciding on a test double. | `04_review.md` — findings table with file:line, concrete rewrite, principle violated |

---

## How they compose

```
break-the-box  ->  bdd-craft  ->  rf-tests  ->  rf-runs
      |                |              |            |
   coverage         scenarios       suite        evidence
                        \________ test-taste ______/
                              (review at any stage)
```

- **break-the-box** decides *what* to test (coverage matrix, boundaries, gaps)
- **bdd-craft** decides *how to say it* (declarative scenarios, literal steps)
- **rf-tests** decides *how to write it* (Robot Framework structure, waits, teardown)
- **rf-runs** decides *why it failed* (triage, evidence retention)
- **test-taste** reviews at any stage (layering, oracle quality, determinism)

Load only what the task needs. The skills are independent but compose in a fixed order.

---

## Using a skill

### In OpenCode / Claude Code

```bash
# 1. Copy skills to your agent's skill directory
cp -r skills ~/.opencode/skill/testing-skills
```

```markdown
# 2. In your agent session, invoke the skill
"Follow skills/break-the-box/SKILL.md and build a coverage brief for the checkout feature. Here is the spec: ..."
```

### Any agent

Load the `SKILL.md` directly as context:

```
"Use break-the-box to build a coverage brief for <feature>. Here is the spec: <paste>."
```

The skill will guide you through its workflow and produce its output artifact.

---

## Skill structure

```
skills/
└── <skill-name>/
    ├── SKILL.md           # The judgment: rules, workflow, output contract
    ├── assets/            # Templates the skill hands back
    │   └── *.md|.robot|.py
    └── references/        # Detail loaded only when needed
        └── *.md
```

---

## Principles baked in

- **Declarative name, literal step** — product language in the title, real keyword with literal args in the step
- **One behavior per test** — if the name needs "and", split it
- **Wait for conditions, never for time** — `Wait Until Keyword Succeeds`, explicit timeout, no blind sleep
- **Prove the outcome before teardown** — evidence survives the reset
- **Narrowest oracle** — a dedicated field beats a generic state string
- **No wrapper keywords** — three literal lines are clearer than one hidden name
- **Triage before fix** — product defect / test-design defect / harness defect, written down
- **Faults in their own suite** — functional proves function, fault proves detection and recovery