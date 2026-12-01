# RF Runs

**Run and diagnose Robot Framework suites on a bench, CI runner, or local machine.**

Use when executing a suite, selecting a subset of tests or tags, reading output.xml and log.html, explaining why a run failed, or deciding whether a failure is a product defect, a test-design defect, or a harness defect. Covers dry runs, reruns, retries, and evidence retention.

---

## Pre-Flight

Before a live run:

1. **Dry run.** Proves every keyword resolves and every argument count is right.
   ```
   robot --dryrun --output NONE --log NONE --report NONE <suite>
   ```
2. **Harness reachable.** Device, broker, port, or service responds. If not, stop: a transport failure is not a test result.
3. **Baseline clean.** No active fault, idle state, outputs off. A dirty baseline turns every case into a coin flip.
4. **Know the expected duration.** A suite that "usually takes 10 minutes" and is at 40 has hung, not slowed.

---

## Selecting What to Run

```
robot --test "Exact Test Name" suite.robot
robot --suite "FEATURE" user_tests/SPECIAL/FEATURE.robot
robot --include feature --include smoke tests/
robot --exclude manual tests/
robot --variable ENV:bench suite.robot
robot --outputdir out/results/20260101_120000 suite.robot
```

- Prefer tag selection (`--include`) over name patterns for regression runs.
- Keep destructive or manual cases behind their own tag so they can be excluded from unattended runs.
- One output directory per run, timestamped. Never overwrite the previous artifact.

---

## Reading a Failure

Work in this order, and stop as soon as the cause is obvious:

1. **Console summary** — which case, which step, which message.
2. **`log.html`** — expand the failing keyword; read the arguments and the returned value, not just the exception.
3. **`output.xml`** — machine truth: statuses, messages, start and elapsed times.

Check the boring explanations first:

- The step before the failing one did not actually do what it claimed.
- Setup or teardown failed, not the test body.
- A timeout was shorter than the real settling time.
- The device was still finishing the previous case.
- A value was overwritten between the stimulus and the assertion.

---

## Triage

| Class | Signature | Action |
|-------|-----------|--------|
| **Product defect** | Behavior contradicts the contract, reproducible on a clean baseline, log shows the wrong state | Report it; do not touch the test |
| **Test-design defect** | Wrong oracle, wrong precondition, wrong timing, impossible stimulus | Fix the test; keep the product finding if one exists |
| **Harness defect** | Transport error, timeout at the transport layer, stale data, missing device | Fix the harness; rerun before judging the product |

Write the class down before rerunning. A rerun without a hypothesis is a coin flip.

---

## Retry Policy

A retry is legitimate when:

- the failure was a transport or setup error,
- the product is known to settle slowly and the bound was demonstrably too tight,
- a documented infrastructure flake occurred and the same step passes on the retry with no code change.

A retry is **not** legitimate when:

- the same case fails at the same step twice,
- it is used to keep a flaky suite green,
- the expected value is changed to match the observed one.

If a retry passes, record both runs and say why the first one failed.

---

## Evidence

Keep, per run:

- `output.xml` (primary evidence),
- the console log,
- the suite and configuration revision,
- a one-paragraph verdict.

Never delete a failing run's artifacts when "cleaning up". That is the only copy of the bug.

---

## Output Contract

This skill produces a run report from [`assets/run-report-template.md`](../assets/run-report-template.md), stored next to the results:

- total, passed, failed, skipped, duration;
- one row per failure: test, step, message, class, next action;
- the run identifier and the artifact path;
- **Definition of done:** every failure is classified; every retry has a stated reason; the artifact path works; no expected value was changed without a recorded cause.

---

## Template preview

!!! example "assets/run-report-template.md"
    ```markdown
    ---
    pack: FEATURE_NAME
    artifact: run
    feature: One line describing the feature under test
    ticket: STORY-000
    owner_skill: rf-runs
    status: verified
    oracle: what the suite is supposed to prove
    evidence: path/to/output.xml
    updated: YYYY-MM-DD
    ---

    # Run Report — FEATURE_NAME

    **Run ID:** 20260101_120000
    **Suite:** path/to/suite.robot
    **Artifact:** out/results/20260101_120000/output.xml
    **Date:** 2026-01-01
    **Duration:** 12m 34s

    ## Summary

    | Total | Passed | Failed | Skipped |
    |-------|--------|--------|---------|

    ## Failures

    | Test | Step | Message | Class | Next Action |
    |------|------|---------|-------|-------------|

    ## Retries

    | Test | Attempt | Reason | Outcome |
    |------|---------|--------|---------|

    ## Verdict

    One paragraph: what happened, what is the dominant failure class, what to do next.
    ```

---

## Next steps

- [View the template](../assets/run-report-template.md)
- [See RF cheatsheet reference](../reference/rf-cheatsheet.md)
- [Follow Recipe 5: A red run](../recipes.md#5-a-red-run)