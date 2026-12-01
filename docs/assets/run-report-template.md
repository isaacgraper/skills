---
pack: FEATURE_NAME
artifact: run
feature: One line describing the area exercised
ticket: STORY-000
owner_skill: rf-runs
status: draft
oracle: what the run is supposed to prove
evidence: path to output.xml and the console log
updated: YYYY-MM-DD
---

# Run Report — FEATURE_NAME

**Run id:** `YYYYMMDD_HHMMSS`
**Suite:** `path/to/suite.robot`
**Selection:** `--include <tag>` / `--test <name>`
**Build / revision:**
**Duration:** total, plus the slowest case

## Summary

| Total | Passed | Failed | Skipped |
| :--- | :--- | :--- | :--- |
| | | | |

## Failures

| Test | Failing step | Message | Class | Next action |
| :--- | :--- | :--- | :--- | :--- |
| | | | product / test / harness | |

## Retries

| Test | Attempt | Reason | Outcome |
| :--- | :--- | :--- | :--- |

## Verdict

One paragraph: what the run proves, what it does not, and whether the build is acceptable for this scope.

## Artifacts

- `output.xml` —
- console log —
- suite revision —
