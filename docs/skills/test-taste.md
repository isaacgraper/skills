# Test Taste

**Apply high-craft testing judgment when writing, refactoring, or reviewing automated tests, including hardware-in-the-loop and bench acceptance suites.**

Use whenever choosing test layers, deciding whether to mock, structuring test data, picking oracles, or auditing test suites in any language or framework.

---

## Four Questions Before Writing Any Test

Answer these in order before generating test code.

### 1. Does this belong at this layer?

| Scenario Shape | Owning Layer | Rule |
|----------------|--------------|------|
| Combinatorial logic, parsing, state math (5+ branches) | **Unit (In-Memory)** | Push down. Never test branch permutations over UI, network, or hardware. |
| Wire serialization, SQL/bus queries, SDK/protocol framing | **Narrow Integration** | Run against the real boundary, container, or local simulator. |
| Critical user or physical workflow across wired subsystems | **Broad-Stack / E2E** | Restrict to core journeys and high-severity fault recovery. |
| Product behavior a technician can only observe through telemetry | **Hardware Acceptance (Bench)** | One behavior per case, literal steps, telemetry oracles only. |

On a bench you cannot mock the actuator, the sensor, or the mains. The device under test is the product. If a behavior cannot be observed through its reported state, it does not belong in an automated bench suite — it belongs in a manual checklist or a probe.

### 2. Should this collaborator be real or a test double?

- **Fast and deterministic in memory?** Use the real collaborator (sociable unit tests). Never mock internal classes or pure domain modules just to isolate a file.
- **Slow, non-deterministic, paid, or hardware-bound?** Introduce a thin boundary seam: use a verified Fake/Stub for fast unit tests, paired with a Narrow Integration test against the real dependency.
- **Never mock the boundary under test.** Mocking a database adapter inside a repository test, or mocking a protocol payload inside a wire test, proves nothing.

### 3. Would an internal rewrite break this test?

- Assert **observable outcomes** (return values, state transitions, emitted events, external telemetry), never internal mechanics (private methods, call counts on internal helpers, local variable names).
- **Ban tautological mocks:** If line 4 configures a mock to return `true` and line 10 asserts the result is `true`, delete the test.
- Do not assert a value the system merely echoes back. Assert what changed because of the stimulus.

### 4. Should this be code or data?

Layer decides:

- **Below E2E** — when 3+ cases share identical flow and differ only by inputs, extract declarative data tables or profiles (*Tests as Data*).
- **E2E and hardware acceptance** — do the opposite: write each value literally inside the test body. No variable indirection for one-off values, no wrapper keyword that hides the steps, no shared step layer. A technician reading the log must see the exact stimulus and the exact expectation.
- **Earn every helper** everywhere else: keep setup inline until 3 suites share identical domain boilerplate.

Duplication is cheap; a hidden step is expensive. Prefer the readable copy over the clever abstraction.

---

## Determinism Rules

- **Poll, never guess.** If a condition is observable, wait for it with an explicit timeout and interval, using the framework's retry helper. Never hand-roll a polling loop the framework already provides.
- **Fixed sleeps are allowed only for three things:** a human operator action, physical settling with no telemetry, or an intentional hold window. Each sleep must be bounded, commented, and tied to something real. Anywhere else it is a bug.
- **Verify pre-state and restore post-state.** Never assume a shared bench, shared database, or shared device starts clean. Gate setup on a baseline check and guarantee recovery in teardown even when assertions fail.
- **Teardown never masks a failure.** Guard cleanup steps individually so one stuck reset does not hide the real error.
- **Never weaken assertions to get green.** When a test fails, prove whether the external contract changed or the system is broken before touching expected values.

---

## Oracle Quality

An oracle is only as good as its specificity.

- **Prefer the narrowest observable signal.** A dedicated field, counter, or index beats a generic state string that other paths also satisfy.
- **If the high-level command is lossy, assert at the layer the device reads.** A friendly setter that converts, rounds, or caches can pass while the feature is never exercised; inject the value the consumer actually parses.
- **Apply the counterfactual:** would this assertion still pass if the feature never engaged? If yes, it is a smoke check, not a test.
- **Assert coherence, not decoration.** Reported state must match observable behavior. Never accept "ready" while an actuator, lock, or job is still engaged.
- **One oracle per behavior.** Stacking five weak assertions does not make one strong one.

---

## Evidence Survival

The test body must prove the outcome before teardown destroys the evidence.

- If teardown resets the device, the post-action validation has to happen in the body first: wait for the final state, assert it, and only then reset.
- A test whose result is "whatever the reset left behind" proves nothing.
- When a transition is long (drain, cooldown, power restore), give it its own bounded wait and record what actually happened.

---

## Unobservable Is Not Untested

If the product does not expose a signal, do not fake coverage.

- Degrade the assertion to what is actually provable, and **rename the test to match what it now proves**.
- Document the gap in the test's description and in the run report.
- Never assert an LED, animation, sound, or display state the harness cannot actually read — and never let a visual check sit in a regression suite as decoration.

---

## Triage Before You Fix

When a suite goes red, classify the failure before editing anything:

1. **Product defect** — behavior contradicts the intended contract.
2. **Test-design defect** — wrong oracle, wrong precondition, wrong timing, impossible stimulus.
3. **Harness defect** — transport, broker, serial link, stale data, tooling.

Write the classification down. Never "fix" a product defect by relaxing an oracle, and never blame the product for a test that asked the wrong question.

---

## Review Output Format

When asked to review or audit existing tests, report findings as a concise table:

| Location | Smell | Before → After | Principle Violated |
|----------|-------|----------------|-------------------|
| `file:line` | Tautological mock / static sleep / wrapper keyword / weak oracle / teardown-masked result / visual assertion | Concrete replacement | Layering / Behavior over structure / Determinism / Oracle quality / Evidence survival |

---

## Output Contract

When asked to review or audit, produce `04_review.md` from [`assets/review-template.md`](../assets/review-template.md):

- Same artifact header as every other document in the pack (`pack`, `artifact`, `feature`, `ticket`, `owner_skill`, `status`, `oracle`, `evidence`, `updated`).
- One row per finding: location (`file:line`), smell, concrete before → after, principle violated.
- A triage summary splitting findings into **product defect**, **test-design defect**, and **harness defect**.
- A short "do first" list ranked by risk, not by count.
- **Definition of done:** every finding has a location and a concrete replacement; no finding says only "improve this"; the verdict names the dominant failure class. The smell vocabulary lives in [`references/smell-catalog.md`](../reference/smell-catalog.md).

---

## Acceptance Suite Conventions

Portable across frameworks (Robot, pytest-bdd, Cucumber, Playwright, custom runners):

- **One self-contained scenario per behavior.** No shared step library whose only job is to hide three literal lines.
- **Header carries identity and traceability:** project, feature, and the ticket/story id each scenario covers.
- **Every scenario is tagged or marked** so CI and the reporting tool can select it.
- **The description states intent, the signal being proven, and any known limitation.**
- **Readable structure:** one `Given` / `When` / `Then` per line, literal arguments on the same line, a blank line between logical groups.
- **Teardown order:** release overrides, clear injected state, disable test-only control channels, reset the device with an explicit bounded wait, then the harness teardown — each step independently guarded.
- **No assertions on HMI, LEDs, displays, or animations** unless the harness genuinely reads them.
- **Dry run first, then a live run, and keep the result artifact as evidence.**

---

## Template preview

!!! example "assets/review-template.md"
    ```markdown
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
    |----------|-------|----------------|-------------------|
    | `file.robot:42` | Static sleep between stimulus and check | `Sleep 30s` → `Wait Until Keyword Succeeds 30s 1s <assertion>` | Determinism |
    | `file.robot:88` | Weak oracle | `state is running` → `cycle index is 13` | Oracle quality |
    | `file.robot:103` | Wrapper keyword hides three steps | inline the three literal steps | Behavior over structure |

    ## Triage

    | Class | Count | Notes |
    |-------|-------|-------|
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
    ```

---

## Next steps

- [View the template](../assets/review-template.md)
- [See smell catalog reference](../reference/smell-catalog.md)
- [Follow Recipe 3: Release audit of existing suites](../recipes.md#3-release-audit-of-existing-suites)