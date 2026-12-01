# Coverage Patterns

Reusable rows for the design brief. Delete what does not apply; do not skip a row because it is hard to test — mark it out of scope with a reason instead.

---

## States to enumerate

- `idle` / `ready` — nothing engaged
- `starting` / `entering` — transition not yet complete
- `running` / `active` — steady state
- `paused` / `suspended` — held by an external condition
- `cancelling` / `stopping` — drain or shutdown in progress
- `faulted` — protective state
- `recovering` — clearing, resetting, restarting
- `exiting` / `finished` — end of run

---

## Events to cross with every state

- start, stop, cancel
- pause and resume
- door / cover / interlock change
- input value change (sensor, switch, signal)
- power loss and restore
- reset (soft and hard)
- mode entry and exit
- duplicate of the event that caused the current state
- timeout expiry
- external command while a transition is in flight

---

## Timing windows

For each timed interaction, record three values:

1. **Too early** — action before the window opens.
2. **On the window** — exactly at the boundary.
3. **Too late** — after the window closes.

For a hold gesture, use **shorter than**, **equal to**, and **longer than** the hold threshold. For an inactivity timeout, test just under and just over, plus a long soak.

---

## Physical dimensions

- **Power:** cut at idle, entering, running, pausing, cancelling, faulted.
- **Sensors:** bounce each one, hold it stuck, and send contradictory combinations.
- **Actuators:** command an already-driven load, cut it mid-cycle, drive it while a mode change lands.
- **Human timing:** press twice, press during a transition, press the wrong key, abandon mid-gesture.
- **Modes:** enter and leave every special mode, then prove the next normal operation is unaffected.
- **Environment:** retry, reconnect, and re-enumeration after a dropped link.

---

## Invariants to assert in exploratory runs

1. **Safe convergence** — any cancel, timeout, or invalid input reaches a safe baseline within bounded time.
2. **State coherence** — reported state matches observable behavior.
3. **Resource isolation** — one channel failing does not disturb an uninvolved one.
4. **Clean recoverability** — the next valid request succeeds without a manual reset.
5. **No leakage** — special mode, injected value, or cleared fault does not survive into normal operation.

---

## Ranking gaps

Rank by **impact × likelihood**, not by how easy the test is:

- **High** — data loss, unsafe output, field-reported failure, unrecoverable state.
- **Medium** — wrong status, delayed convergence, recoverable fault.
- **Low** — cosmetic, already covered by a weaker test.

---

## Source

From [`skills/break-the-box/references/coverage-patterns.md`](https://github.com/isaacgraper/skills/blob/main/skills/break-the-box/references/coverage-patterns.md)