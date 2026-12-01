# Break the Box

**Design adversarial black-box test cases, boundary matrices, and exploratory test charters for software and hardware-in-the-loop products without coupling to implementation.**

Use when deriving test cases from specs, validating stateful devices or services, exploring edge cases, or auditing test coverage gaps.

---

## Core philosophy

Validate systems from the outside in. Source code and firmware represent how an engineer *thinks* the system works; black-box testing verifies what users, callers, and physical environments actually experience.

---

## Workflow: Outside-In Test Design

### 1. Design Black-Box First

- Start from external specifications, protocol/API contracts, user workflows, and physical constraints — **before** reading implementation source.
- Never copy a developer's `if/else` structure to build your test matrix; doing so mirrors missing branches and unguarded states directly into your suite.
- Read source afterwards only for **root-cause attribution** and to find undocumented protocol paths — never to generate cases.
- **The running system beats any configuration file.** When the repository says a feature is disabled but the device accepts the interaction, record both and trust the observation. Config drift between builds is normal.

### 2. Slice Inputs by Equivalence & Window Edges

Collapse redundant happy-path values and concentrate coverage on decision boundaries:

| Partition Type | Values to Probe |
|----------------|-----------------|
| **Nominal** | One clean representative value near the center of the valid range. |
| **Window Edges** | `min - delta` (reject/clamp), `min` (accept), `max` (accept), `max + delta` (reject/fault). |
| **Timing Windows** | `window - delta` (too early), `window`, `window + delta` (too late), and `hold - delta` / `hold` / `hold + delta` for press-and-hold gestures. |
| **Degenerate / Empty** | Zero, empty payload, null/missing fields, minimum/maximum length or duration. |
| **Hostile / Malformed** | Out-of-range scalars, inverted bounds (`min > max`), unexpected types, stale timestamps. |

### 3. Attack the Blank Cells in the `State × Event` Matrix

Specifications only draw happy-path arrows (`Idle → Active → Idle`). Real defects hide in unstated cells. Map every reachable state against every possible event:

- **Duplicate / idempotent triggers:** Send `Start` when already `Active`, or `Stop` when already `Idle`.
- **Mid-transition interruptions:** Trigger cancel, stop, mode switch, power loss, or disconnect *while* the system is ramping, settling, or awaiting acknowledgement.
- **Rapid bounce / cadence stress:** Fire valid commands back-to-back faster than the settling window without exceeding rate limits.
- **Dirty pre-state carryover:** Execute a normal workflow immediately after an aborted, timed-out, or faulted run without restarting the system.

For physical or embedded products, add the dimensions a pure software model forgets:

| Dimension | What to Vary |
|-----------|--------------|
| **Power** | Cut and restore at every state: idle, entering, running, pausing, cancelling, faulted. |
| **Sensors / inputs** | Bounce each switch or signal, including contradictory combinations and stuck values. |
| **Actuators** | Command a load that is already driven, cut it mid-cycle, and drive it while a mode change lands. |
| **Human timing** | Press too early, too late, too long, twice, and during a transition window. |
| **Modes** | Enter and leave every special mode and prove no state leaks into the next normal operation. |
| **Destructive actions** | Power removal, cable pull, force reset — schedule these last. |

### 4. Probe Before You Automate

When the entry gesture, the oracle, or the observable signal is uncertain, do not guess and do not read the config and assume:

1. Write a throwaway probe that drives the interaction and logs the raw state every second.
2. Record what actually happens, including timings and state names you did not expect.
3. Delete the probe, then write the real suite around the proven gesture and the proven oracle.

A probe costs minutes; a suite built on a guessed oracle costs a day of red runs.

### 5. Validate Exploratory Runs Against Universal Invariants

When exploring undocumented interactions where no exact output scalar is specified, assert these oracles:

1. **Safe Convergence:** Any cancel, timeout, or invalid input leaves outputs and resources inside a safe baseline window within bounded time.
2. **State Coherence (No Split-Brain):** Reported status and telemetry match actual observable behavior — never reporting `Ready/Idle` while an actuator, lock, or job remains engaged.
3. **Resource Isolation:** Driving or faulting Channel/Resource A never causes uninvolved Channel/Resource B to drift outside baseline bounds.
4. **Clean Recoverability:** After any handled error or interrupted transition, the next valid request succeeds normally without manual reset.
5. **No Leakage:** A special mode, injected value, or cleared fault does not survive into the next normal operation.

### 6. Order Runs From Cheap to Destructive

```
functional happy paths → boundary and error cases → long-running / inactivity
→ exploratory charters → power cut and physical disconnects (last)
```

A destructive step can kill the transport and strand the rest of the run. Put it last, and make the harness tolerate a dropped link and re-enumeration before concluding failure.

### 7. Pass the Single-Bug Litmus Test

Before keeping any test case — or promoting an exploratory finding into automated CI — answer both:

> *"Which specific failure mode turns this test RED while every other test stays GREEN?"*
>
> *"Would this test still pass if the feature never engaged?"*

If the second answer is yes, the oracle is too weak: replace it with the narrowest signal the product exposes.

- Keep open-ended exploration as lightweight **Charter Cards** (`Explore [target] With [inputs/interruptions] To Discover [invariant risk]`).
- Promote to automated regression suites **only** deterministic boundary contracts and minimal reproductions of discovered bugs.
- Keep fault detection in its own suite; functional suites prove function, fault suites prove detection and recovery.

---

## Output Contract

This skill produces `01_brief.md`: the coverage brief for one feature.

- Start from [`assets/design-brief-template.md`](../assets/design-brief-template.md); every artifact carries the same header (`pack`, `artifact`, `feature`, `ticket`, `owner_skill`, `status`, `oracle`, `evidence`, `updated`).
- Use the status vocabulary: `draft` → `reviewed` → `implemented` → `verified`, or `blocked`.
- Every gap gets an id (`GAP-01`, …) and a one-line risk statement, so a scenario and a ticket can both point at it.
- **Definition of done:** every reachable state crossed with every relevant event; boundary and timing values listed with the exact numbers; out-of-scope named explicitly; gaps ranked by risk, not by discovery order.

See [`references/coverage-patterns.md`](../reference/coverage-patterns.md) for the matrix rows, physical dimensions, timing windows, and invariant checklist to reuse.

---

## Template preview

!!! example "assets/design-brief-template.md"
    ```markdown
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
    What the feature promises, who depends on it, and what breaks if it fails.

    ## 2. States × Events
    Every reachable state against every event that can arrive in it.

    | # | State | Event | Expected behavior | Covered by |
    |---|-------|-------|-------------------|------------|

    ## 3. Inputs and boundaries
    | Input | Below | At | Above | Expected behavior per band |

    ## 4. Timing windows
    | Window | Before | On window | After | Expected |

    ## 5. Physical and environmental dimensions
    Power interruption per state, sensor bounce, stuck actuator, door or cover position, mode leakage, operator timing.

    ## 6. Gaps, ranked by risk
    | Id | Gap | Risk if unhandled | Proposed scenario | Status |

    ## 7. Out of scope
    What this pack deliberately does not cover, and where it lives instead.

    ## 8. Open questions
    Anything that needs the product owner, a probe, or a bench run before a scenario can be written.
    ```

---

## Anti-patterns

| Smell | Why it hurts | Instead |
|-------|--------------|---------|
| Reading source to generate cases | Mirrors implementation blind spots | Derive from spec, user workflow, physical constraints |
| Only happy-path values | Misses boundaries where defects cluster | Probe window edges, timing windows, degenerate inputs |
| No state×event matrix | Blank cells = untested transitions | Map every state × every event |
| Guessing the oracle | Suite built on wrong assumption | Write a probe first |
| Destructive tests first | Kills transport, strands run | Order cheap → destructive |

---

## Next steps

- [View the template](../assets/design-brief-template.md)
- [See coverage patterns reference](../reference/coverage-patterns.md)
- [Follow Recipe 1: New feature from spec](../recipes.md#1-a-new-feature-from-a-spec)