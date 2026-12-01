---
pack: FEATURE_NAME
artifact: brief
feature: One line describing the behavior under test
ticket: STORY-000
owner_skill: break-the-box
status: draft
oracle: the narrowest signal that proves the feature works
evidence: what the test body captures before teardown
updated: YYYY-MM-DD
---

# Coverage Brief — FEATURE_NAME

## 1. Intent and risk

What the feature promises, who depends on it, and what breaks if it fails. Two or three sentences. Name the worst realistic failure, not the most likely one.

## 2. States × Events

Every reachable state against every event that can arrive in it. Blank cells are the point.

| # | State | Event | Expected behavior | Covered by |
| :--- | :--- | :--- | :--- | :--- |
| 1 | idle | start | enters running | |
| 2 | running | start again | ignored, stays running | |
| 3 | running | cancel | drains, then idle | |
| 4 | entering | cancel | canceled cleanly, no stuck output | |

## 3. Inputs and boundaries

| Input | Below | At | Above | Expected behavior per band |
| :--- | :--- | :--- | :--- | :--- |
| level threshold | | | | |

## 4. Timing windows

Windows, holds, and timeouts are inputs too.

| Window | Before | On window | After | Expected |
| :--- | :--- | :--- | :--- | :--- |
| post-power-on entry | | | | |
| press-and-hold | | | | |
| inactivity exit | | | | |

## 5. Physical and environmental dimensions

Power interruption per state, sensor bounce, stuck actuator, door or cover position, mode leakage, operator timing. Delete rows that do not apply.

## 6. Gaps, ranked by risk

| Id | Gap | Risk if unhandled | Proposed scenario | Status |
| :--- | :--- | :--- | :--- | :--- |
| GAP-01 | | high / medium / low | SC-01 | open |

## 7. Out of scope

What this pack deliberately does not cover, and where it lives instead. An empty section is a red flag.

## 8. Open questions

Anything that needs the product owner, a probe, or a bench run before a scenario can be written.
