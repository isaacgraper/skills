# Robot Framework Cheat Sheet

## Settings that matter

| Setting | Use |
|---------|-----|
| `Documentation` | Intent, trusted signal, limitations, ticket id |
| `Library` | Import only what the suite uses |
| `Resource` | Shared keywords/variables; avoid for acceptance suites |
| `Variables` | Variable file; prefer literals |
| `Test Setup` / `Test Teardown` | Per-case baseline and guarded cleanup |
| `Suite Setup` / `Suite Teardown` | Once per suite; keep short |
| `Test Timeout` | Safety net for hangs |
| `Test Template` | Genuinely tabular cases only |
| `Force Tags` / `Default Tags` | Avoid; tag each case explicitly |
| `Metadata` | Reporting metadata (feature, project) |

---

## Time and waiting

```robotframework
Sleep    2s
Wait Until Keyword Succeeds    30s    1s    Some Condition Keyword
Wait Until Keyword Succeeds    2 min    5s    Device Is Idle
```

- Time formats: `1s`, `500ms`, `2 min`, `1h 30min`.
- `Wait Until Keyword Succeeds` takes `timeout`, `retry interval`, keyword, arguments.
- `Wait Until Keyword Succeeds` inside teardown fails the teardown if the condition never holds — wrap it when the reset may be stuck.
- Never build a polling loop with `FOR` + `Sleep`; that is what the wait keyword is for.

---

## Control flow (RF 7)

```robotframework
IF    ${count} > 3
    Log    many
ELSE IF    ${count} == 0
    Log    none
ELSE
    Log    some
END

FOR    ${i}    IN RANGE    1    4
    Log    ${i}
END

FOR    ${item}    IN    alpha    beta
    Log    ${item}
END

WHILE    ${running}
    ${running}=    Check Something
END

TRY
    Do Risky Thing
EXCEPT    Error Message
    Log    handled
FINALLY
    Clean Up
END
```

---

## Variables

```robotframework
${name}          scalar
@{list}          list
&{dict}          dictionary
${dict.key}      dictionary item
${list}[0]       list item
VAR    ${local}    value    scope=TEST
```

- Suite variables live in `*** Variables ***`; `${PROJECT}` and `${FEATURE}` are the usual justified ones.
- Do not put one-off numbers in a variable at acceptance level.
- `BuiltIn.Set Test Variable` leaks across cases; prefer `VAR`.

---

## Assertions

```robotframework
Should Be Equal         ${actual}    ${expected}
Should Be Equal As Integers    ${actual}    1
Should Not Be Empty     ${value}
Should Be True          ${condition}
Should Contain          ${text}    ${fragment}
```

Prefer a domain keyword that names the signal and prints the observed value in its failure message. Avoid asserting on a whole dictionary dump.

---

## Failure handling

```robotframework
${ok}=    Run Keyword And Return Status    Device Is Idle
Run Keyword And Ignore Error    Reset Device
Run Keyword And Continue On Failure    Check Optional Thing
```

- `Run Keyword And Ignore Error` — cleanup only.
- `Run Keyword And Continue On Failure` — accumulate soft checks, then fail at the end.
- Never use these to make a broken assertion pass.

---

## Command line

```
robot --dryrun --output NONE --log NONE --report NONE suite.robot
robot suite.robot
robot --test "Exact Test Name" suite.robot
robot --suite "Suite Name" tests/
robot --include tag --exclude manual tests/
robot --variable NAME:value suite.robot
robot --outputdir out/results suite.robot
```

Precedence: `--include` then `--exclude`; tag patterns support `AND`, `OR`, `NOT`.

---

## Results

| File | Use |
|------|-----|
| `output.xml` | Machine-readable evidence; parse for statuses and messages |
| `log.html` | Step-by-step human debugging; find the failing keyword |
| `report.html` | Summary by suite and tag |

---

## Common errors

| Error | Cause | Fix |
|-------|-------|-----|
| `No keyword with name ... found` | Missing library, typo, or wrong import path | Add the library or fix the path; dry run |
| `Multiple keywords matching name ...` | Two imports expose the same keyword | Remove the redundant library |
| `Variable '${x}' not found` | Used before assignment or wrong case | Define it in `*** Variables ***` or `VAR` |
| `Keyword 'X' expected N arguments, got M` | Wrong arity | Read the keyword signature |
| `Resource file ... does not exist` | Path is relative to the suite file | Correct the relative path |
| `Setting 'X' is not allowed` | Used per-case setting in `*** Settings ***` or vice versa | Move to the right section |
| Suite passes alone, fails together | Shared state leaking | Give each case its own baseline |

---

## Source

From [`skills/rf-tests/references/rf-cheatsheet.md`](https://github.com/isaacgraper/skills/blob/main/skills/rf-tests/references/rf-cheatsheet.md)