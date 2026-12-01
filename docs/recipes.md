# Recipes

End-to-end flows. Each recipe is a prompt you can paste, the artifacts it should produce, and the next step.

---

## 1. A new feature from a spec

**When:** you have a story, a spec section, or a release note and no tests yet.

**Prompt**

> Use `break-the-box` to build a coverage brief for \<feature\>. Here is the spec: \<paste\>.
> Then use `bdd-craft` to draft the scenarios from the top gaps, and stop for review.

**Output**

- `01_brief.md` — states × events, boundaries, timing windows, ranked gaps
- `02_scenarios.md` — ids, literal steps, bounded outcomes

**Next:** review the scenarios, then `rf-tests` to implement, then `rf-runs` to execute.

---

## 2. A field bug into a regression test

**When:** something failed in the field and you want it to never pass silently again.

**Prompt**

> Use `break-the-box` to reduce this report to the smallest reproduction and the one invariant it broke.
> Then use `bdd-craft` to write the regression scenario, and `rf-tests` to implement it.

**Output**

- a one-scenario brief with the field report quoted
- one scenario with the exact stimulus and the narrowest oracle
- one test case, tagged, with the ticket id

**Next:** `rf-runs` on a clean baseline; keep `output.xml` as the proof.

---

## 3. Release audit of existing suites

**When:** before a release, or when a suite has become noisy.

**Prompt**

> Use `test-taste` to audit \<paths\>. Report only findings that change a verdict, with `file:line`.

**Output**

- `04_review.md` — location, smell, before → after, principle
- triage: product defect vs test-design defect vs harness defect
- a short "do first" list ranked by risk

**Next:** fix the test-design defects first, then rerun to see whether the product findings survive.

---

## 4. Manual procedure into executable scenarios

**When:** a test plan or a technician's checklist exists only as prose.

**Prompt**

> Use `bdd-craft` to turn this procedure into scenarios. Keep physical steps manual, with a prompt and a bounded wait.

**Output**

- scenarios with one `When`, verified `Given`, bounded `Then`
- manual steps marked, with the operator prompt
- limitations listed where the harness cannot observe the outcome

**Next:** `rf-tests` for the harness code, `rf-runs` for the first live pass.

---

## 5. A red run

**When:** a suite failed and you need a verdict, not a retry.

**Prompt**

> Use `rf-runs` to diagnose \<run\>. Classify each failure as product, test-design, or harness, and tell me what to do next.

**Output**

- run report with counts, failing step, message, class
- retry log with reasons
- artifact paths

**Next:** if product → report it; if test → `test-taste` or `bdd-craft` to fix the oracle; if harness → fix and rerun before judging the build.

---

## Combining skills

The skills are independent, but they compose in a fixed order:

```
break-the-box  ->  bdd-craft  ->  rf-tests  ->  rf-runs
      |                |              |            |
   coverage         scenarios       suite        evidence
                        \________ test-taste ______/
                              (review at any stage)
```

- `bdd-craft` decides what a scenario says
- `rf-tests` decides how it is written
- `rf-runs` decides why it failed
- `test-taste` reviews at any stage (layering, oracle quality, determinism)

Load only what the task needs.

---

## Quick reference: skill prompts

| Skill | Starter prompt |
|-------|----------------|
| break-the-box | `"Use break-the-box to build a coverage brief for <feature>. Spec: <paste>"` |
| bdd-craft | `"Use bdd-craft to draft scenarios from this brief. Stop for review before implementing."` |
| rf-tests | `"Use rf-tests to implement these scenarios as a Robot Framework suite. Dry-run required."` |
| rf-keywords | `"Use rf-keywords to design a keyword library for <domain>. No pass-through wrappers."` |
| rf-runs | `"Use rf-runs to diagnose this run. Classify every failure and give next actions."` |
| test-taste | `"Use test-taste to audit this suite. Report findings with file:line and concrete rewrites."` |