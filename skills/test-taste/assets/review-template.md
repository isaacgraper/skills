---
pack: FEATURE_NAME
artifact: review
feature: One line describing the area reviewed
ticket: STORY-000
owner_skill: test-taste
status: draft
oracle: what the reviewed suite is supposed to prove
evidence: where the failing run and its output artifact live
updated: YYYY-MM-DD
---

# Suite Review — FEATURE_NAME

**Scope:** files reviewed, number of cases, date, and the run artifact used as evidence.

## Findings

| Location | Smell | Before → After | Principle violated |
| :--- | :--- | :--- | :--- |
| `file.robot:42` | Static sleep between stimulus and check | `Sleep 30s` → `Wait Until Keyword Succeeds 30s 1s <assertion>` | Determinism |
| `file.robot:88` | Weak oracle | `state is running` → `cycle index is 13` | Oracle quality |
| `file.robot:103` | Wrapper keyword hides three steps | inline the three literal steps | Behavior over structure |

## Triage

| Class | Count | Notes |
| :--- | :--- | :--- |
| Product defect | | behavior contradicts the contract |
| Test-design defect | | wrong oracle, precondition, timing, or stimulus |
| Harness defect | | transport, tooling, stale data |

## Do first

Ranked by risk, not by count. One line each, with the file and the change.

1.
2.
3.

## Not changing

Findings deliberately left alone, and why: covered elsewhere, out of scope for this release, or blocked on a product decision.
