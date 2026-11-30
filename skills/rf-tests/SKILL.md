---
name: rf-tests
description: Write, refactor, and review Robot Framework test suites (.robot files) for product, API, UI, and hardware acceptance testing. Use when creating a new .robot file, adding or splitting test cases, fixing a suite that will not parse, or auditing Robot structure, waits, and teardown. Covers suite layout, literal values, Given-When-Then steps, timeouts, tags, imports, and the dry-run gate.
---

# RF Tests

A `.robot` file is the deliverable, not the by-product. One suite proves one feature; one test case proves one behavior. If a technician cannot read the log and say exactly what was stimulated and what was expected, the file is not finished.

## Suite Layout

Use this order, always:

```
*** Settings ***
Documentation     What this suite proves, the signal it trusts, known limits.
Library           <only the libraries this suite uses>
Test Setup        <baseline>
Test Teardown     <guarded cleanup, destructive step last>

*** Variables ***
${PROJECT}        <project name>
${FEATURE}        <feature name>

*** Test Cases ***
Behavior In A Sentence
    [Tags]    ${FEATURE}
    Given <verified baseline>
    When <one stimulus>
    Then <bounded assertion>

*** Keywords ***
<local keyword, only if genuinely reused inside this suite>
```

Start from [`assets/suite-template.robot`](assets/suite-template.robot).

## Rules

### 1. One behavior per test case

If the name needs "and", split it. Sequence belongs in the plan, not in one long case.

### 2. Name it as a sentence

`Water Present Is Cleared When Min Switch Is Closed` — subject, condition, outcome. No `Test01`, no ticket id in the name (put the id in `Documentation` or a tag).

### 3. Literal values by default

Inline one-off data: hold times, thresholds, byte sequences, expected codes, channel ids. A variable is earned by suite identity (`${PROJECT}`, `${FEATURE}`), a documented protocol constant, or a genuinely tabular template. Never a `reconnect_wait` that hides a number the reader needs.

### 4. Literal steps, no wrapper

One `Given` / `When` / `Then` per line, literal arguments on the same line, blank line between groups. Do not create a keyword whose body is three lines and whose name hides them. If a reviewer has to open the keyword to understand the test, the test is not written yet.

### 5. Wait for conditions, never for time

```robotframework
Wait Until Keyword Succeeds    30s    1s    Device Is Idle
```

- Every condition gets an explicit timeout and interval.
- Never hand-roll a polling loop; the framework already has one.
- Bare `Sleep` is allowed only for an operator action, physical settling with no telemetry, or an intentional hold — and must be commented.
- Add `[Timeout]` to a case when a hang is plausible.

### 6. Setup proves the baseline; teardown never hides a failure

- `Test Setup` asserts the starting state: idle, outputs off, no active fault, overrides cleared.
- `Test Teardown` releases overrides, clears injected state, disables test-only channels, resets the device with a bounded wait, then runs the harness teardown.
- Guard each cleanup step individually (`Run Keyword And Ignore Error`) so one stuck reset does not swallow the real failure.
- Anything the test must observe happens **before** teardown resets the device.

### 7. Assert through domain keywords

Prefer a keyword that names the signal and fails with a readable message (`Device Is Idle`, `The "Level" Status Value Should Be 1`) over `Should Be Equal` on a dumped dictionary. Assert the specific field, not the whole blob.

### 8. Tags and documentation

- `[Tags]    ${FEATURE}` on every case so CI and the report can select it.
- `Documentation` states intent, the trusted signal, and any limitation or ticket id.
- Optional `[Timeout]` and `[Setup]`/`[Teardown]` only when a case genuinely differs.

### 9. Import only what you use

- Every unused `Library` line is a keyword collision waiting to happen.
- Two libraries exposing the same keyword name cause `Multiple keywords matching name ...`; know what an aggregate library already re-exports before importing another.
- Fix import paths relative to the suite file, and verify with a dry run rather than guessing.

### 10. Templates only for interchangeable rows

`Test Template` and `[Template]` are for genuinely tabular data. For acceptance cases, explicit scenarios are usually clearer and easier to debug.

## Robot 7 Quick Notes

- Control flow is native: `IF` / `ELSE IF` / `ELSE`, `FOR ... IN RANGE`, `WHILE`, `TRY` / `EXCEPT` / `FINALLY`.
- `VAR    ${name}    value` declares a local variable; prefer literals anyway.
- `Run Keywords    step one    AND    step two` chains steps in setup/teardown.
- Embedded arguments: `Set "${channel}" Output To ${state}` defines a keyword whose name contains the arguments.
- `${var}` in a keyword name is an argument, not interpolation — use it deliberately.
- Full syntax and CLI reference: [`references/rf-cheatsheet.md`](references/rf-cheatsheet.md).

## Pre-Flight Gate

Never hand over a suite that has not been dry-run:

```
robot --dryrun --output NONE --log NONE --report NONE <suite>
```

A dry run proves every keyword exists and every argument count resolves. Then run live and keep the result artifact as evidence.

## Anti-Patterns

| Smell | Why it hurts | Instead |
| :--- | :--- | :--- |
| Keyword that wraps three lines | Hides the stimulus; log becomes unreadable | Inline the steps |
| `Sleep 20s` after a stimulus | Slow, flaky, and often still wrong | `Wait Until Keyword Succeeds` |
| `Should Be Equal    ${dict}    {...}` | Unreadable diff | Assert the specific field |
| Tests that depend on run order | Pass in the suite, fail alone | Each case sets its own baseline |
| Teardown that swallows errors | Real failure masked | `Run Keyword And Ignore Error` per step, and assert first |
| Copy-pasted suite with one constant changed | Diverges silently | One suite with explicit cases |
| Variable file for two constants | Indirection without reuse | Literals in the suite |

## Output Contract

This skill produces `03_suite.robot`: the executable suite for one feature pack.

- Start from [`assets/suite-template.robot`](assets/suite-template.robot) and keep its header order.
- One test case per scenario id from `02_scenarios.md`; put the id in the `Documentation` or a tag so the trace is explicit.
- **Definition of done:** dry run passes; every case has a verified baseline and a bounded assertion; no wrapper keywords; no magic variables; teardown guarded and destructive step last; tags present on every case.
