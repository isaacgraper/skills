---
pack: FEATURE_NAME
artifact: scenarios
feature: One line describing the behavior under test
ticket: STORY-000
owner_skill: bdd-craft
status: draft
oracle: the narrowest signal that proves the feature works
evidence: what the test body captures before teardown
updated: YYYY-MM-DD
---

# Scenarios — FEATURE_NAME

One scenario per behavior. Ids are stable: a suite, a review row, and a ticket all point at them.

## SC-01: <sentence describing the behavior>

```gherkin
Given <verified baseline>
When <one stimulus>
Then <bounded, specific outcome>
And <isolation or secondary outcome, optional>
```

- **Oracle:** the exact signal and value.
- **Evidence:** what is captured, and before which cleanup.
- **Notes:** limitation, ticket, or reason for the bound.

## SC-02: <sentence describing the behavior>

```gherkin
Given <verified baseline>
When <one stimulus>
Then <bounded, specific outcome>
```

- **Oracle:**
- **Evidence:**
- **Notes:**

---

## Coverage map

| Scenario | Behavior | Gap id | Status |
| :--- | :--- | :--- | :--- |
| SC-01 | | GAP-01 | draft |

## Not covered

Behaviors deliberately left out, with the reason and where they live instead.
