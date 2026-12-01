# BDD Craft

**Write, refactor, and review BDD scenarios and Given-When-Then acceptance cases for products, APIs, UIs, and hardware benches.**

Use when turning a story, spec, test plan, spreadsheet, or manual procedure into executable scenarios, drafting Gherkin for review, auditing scenario wording, or deciding where one scenario ends and the next begins. Covers declarative naming, literal steps, bounded outcomes, traceability, and keeping fault cases separate from functional ones.

---

## The Core Rule: Declarative Name, Literal Step

Two layers, two languages. Getting this wrong is the most common BDD failure.

| Layer | Speaks | Example |
|-------|--------|---------|
| **Scenario title and description** | Product language | `Water is reported present when the low-level switch opens` |
| **Step line** | The real keyword, with literal arguments | `When the operator holds the select key for 6000 ms` |

- Never invent a prose step that only exists to hide three real lines. If a reviewer cannot see the actual stimulus and the actual expectation, the step is debt.
- Never let a transport key or memory register into the scenario *title*. What travels over the wire is an implementation detail; what the user experiences is the scenario.
- **Exception — lossy or lying high-level commands.** When the friendly API converts, rounds, or caches away the value the device actually consumes, inject and assert at the layer the device reads, keep the bytes literal, and state why in one line. A clean scenario that never exercises the feature is worse than a literal one that does.

---

## Scenario Semantics

Treat each scenario as one controlled state transition.

- **`Given` is verified, not assumed.** Every precondition is asserted against the device before acting. Never assume a bench, queue, or channel starts clean.
- **One `When`.** One logical action or external event. `And` continues the block it follows; it never introduces a second stimulus. The only sanctioned exception is a deliberate mid-transition interruption (`Given the device is ramping` / `When cancel arrives`).
- **`Then` is bounded and specific.** Every outcome has a timeout and a poll interval, and names the narrowest signal the product exposes — a dedicated field or index beats a generic state string other paths also satisfy.
- **Prove the outcome before teardown.** If cleanup resets the device, the `Then` must observe and record the final state first. Cleanup belongs to teardown; evidence belongs to the body.
- **Assert isolation where it matters.** A stimulus that touches channel A must leave channel B inside its baseline.

---

## One Behavior Per Scenario

If the name needs "and", it is two scenarios. Sequence belongs in the test plan, not in a mega-scenario.

```gherkin
Scenario: Exiting service mode returns the device to programming
  Given the device is in service mode
  When the operator presses the select key three times
  Then the device reports programming mode within 10 seconds

Scenario: Exiting service mode clears the service cycle index
  Given the device is in service mode
  When the operator presses the select key three times
  Then the reported cycle index is 0 within 10 seconds
```

---

## Literal Values, Not Indirection

At acceptance level, the value is part of the specification.

- Inline one-off data: hold durations, thresholds, byte sequences, expected codes, channel ids.
- Variables are earned only by suite identity (project, feature), a documented protocol constant, or a genuinely tabular template.
- **Variants:** prefer one explicit scenario per variant when the count is small and the behavior is the important part. Reach for a `Scenario Outline` or data table only when the behavior is identical and the value set is large.
- Never a variable called `reconnect_wait` hiding a number a reviewer needs to see.

---

## Lean Abstraction

- Default to zero new step libraries, resource files, or wrapper keywords.
- A local keyword is earned when two or more suites need the exact same domain phrase.
- Reject one-line pass-through wrappers that rename a platform keyword without raising the language to product terms.
- Reject the opposite too: a "reusable" step so generic that the scenario stops saying what it tests.

---

## Scenarios You Must Always Write

1. **The real workflow** — the happy path as the user performs it, not as the API allows it.
2. **Boundary and timing** — below, at, and above each limit; too early, on the window, too late; hold shorter, equal, longer.
3. **Fault and recovery** — detection, protective behavior, clearing, and a successful next operation. Keep these in a fault suite, never mixed into functional scenarios.
4. **Mid-transition interruption** — cancel, stop, mode switch, or power loss while the system is ramping or settling.
5. **Manual operator steps** — when a step needs a human (mains, cabling, physical load), say so, prompt in the log, and wait with a bound. Never pretend it was automated.
6. **The unobservable gap** — if the product exposes no signal, assert what is provable and name the limitation. Do not fake coverage.

---

## Anti-Patterns

| Smell | Why it hurts | Instead |
|-------|--------------|---------|
| `Given the device is ready` | "Ready" is undefined and often false on a dirty bench | Assert the exact baseline |
| `When the full happy path runs` | Many stimuli, one result; failure is unattributable | One stimulus per scenario |
| `Then it works` | No oracle | Name the field, value, and timeout |
| `Then the status LED turns green` | Unreadable by the harness | Assert the reported state that drives it |
| `Sleep 30s` between stimulus and check | Slow and flaky | Poll the condition with a timeout |
| `And` starting a new stimulus | Breaks Given/When/Then semantics | New `When`, new scenario |
| Variable for a one-off value | Reviewer cannot see the actual test | Inline literal |
| Clean prose step wrapping three commands | Hides the real stimulus | Call the real keywords |
| Raw protocol key in the title | Couples the specification to transport | Move it into the step, with a note |

---

## Review Output

When reviewing existing scenarios, report before rewriting:

| Scenario / Step | BDD Smell | Declarative Rewrite |
|-----------------|-----------|---------------------|
| `file:line` | Transport leak / multi-When script / weak oracle / prose wrapper / magic variable | Clean `Given / When / Then` or corrected step |

---

## Output Contract

This skill produces `02_scenarios.md`: the reviewed scenario set for one feature.

- Start from [`assets/scenario-template.md`](../assets/scenario-template.md); every artifact carries the same header (`pack`, `artifact`, `feature`, `ticket`, `owner_skill`, `status`, `oracle`, `evidence`, `updated`).
- Use the status vocabulary: `draft` → `reviewed` → `implemented` → `verified`, or `blocked`.
- Give each scenario an id (`SC-01`, `SC-02`, …) so a suite, a review row, and a ticket can all point at it.
- **Definition of done:** one scenario per behavior; every `Given` asserted; one `When`; every `Then` bounded and specific; limitations written down; ids assigned.

See [`references/gherkin-patterns.md`](../reference/gherkin-patterns.md) for boundary, fault, interruption, manual-step, and variant patterns.

---

## Workflow

1. **Draft in chat.** Present the scenarios before writing any harness code — prose is cheap to change.
2. **Check vocabulary** against the real keyword library. If a step does not exist, say so; never invent a keyword and hope.
3. **Review** the drafts with the owner: intent, oracle, limitation, scope.
4. **Implement** the reviewed scenarios in the suite, same words.
5. **Dry run**, then **live run**, keeping the result artifact as evidence.
6. **Triage** any failure as product defect, test-design defect, or harness defect — never by editing the expected value until the cause is known.

---

## Template preview

!!! example "assets/scenario-template.md"
    ```markdown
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

    ## SC-01: Declarative scenario name

    ```gherkin
    Given <verified baseline>
    When <one stimulus with literal arguments>
    Then <bounded assertion with timeout>
    ```

    ## SC-02: Boundary case at lower edge
    ...

    ## Coverage map

    | Scenario | Behavior | Gap id | Status |
    |----------|----------|--------|--------|

    ## Notes
    Limitations, harness gaps, mock behavior, etc.
    ```

---

## Next steps

- [View the template](../assets/scenario-template.md)
- [See Gherkin patterns reference](../reference/gherkin-patterns.md)
- [Follow Recipe 1: New feature from spec](../recipes.md#1-a-new-feature-from-a-spec)