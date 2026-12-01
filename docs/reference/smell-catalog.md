# Smell Catalog

Use these names in the review table so findings are comparable across suites.

---

## Structure and layering

- **Wrapper keyword** — a step that hides three literal lines and cannot be read in the report.
- **Wrong layer** — combinatorial logic tested through a UI or a bench.
- **Test pyramid inversion** — many slow end-to-end cases for what a unit test could prove.
- **Shared mutable state** — cases pass in order and fail alone.

---

## Oracle

- **Weak oracle** — a generic state string other paths also satisfy.
- **Tautology** — the test configures the answer it asserts.
- **Echo assertion** — asserts a value the system merely returns.
- **Missing isolation** — one channel changes and nothing checks the others.
- **Unbounded wait** — "eventually" with no timeout.

---

## Determinism

- **Static sleep** — a fixed delay where a condition is observable.
- **Polling loop** — hand-rolled waiting the framework already provides.
- **Clock or ordering dependence** — passes on a fast machine only.
- **Retry as a fix** — a flaky test kept green by re-running it.

---

## Evidence

- **Teardown-masked result** — the reset erases the outcome before it is asserted.
- **Unobservable assertion** — LEDs, sounds, animations the harness cannot read.
- **Silent cleanup** — teardown failure swallowed together with the real failure.

---

## Data

- **Magic variable** — a one-off value hidden behind a name (`reconnect_wait`).
- **Copy-paste variant** — the same suite duplicated per SKU instead of explicit scenarios.
- **Impossible precondition** — injecting a state the hardware cannot physically be in.
- **Stale fixture** — data that no longer matches the product generation.

---

## Source

From [`skills/test-taste/references/smell-catalog.md`](https://github.com/isaacgraper/skills/blob/main/skills/test-taste/references/smell-catalog.md)