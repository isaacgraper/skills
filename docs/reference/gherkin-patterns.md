# Gherkin Patterns

Reusable shapes. Keep the wording specific to the product; do not copy these placeholders.

---

## Happy path

```gherkin
Given the device is idle and no fault is active
When the operator selects program 2 and starts it
Then the device reports running within 5 seconds
And the cycle index is 1
```

---

## Boundary

```gherkin
Given the device is idle
When the level input is set one step below the threshold
Then the device reports no water present within 10 seconds

Given the device is idle
When the level input is set exactly at the threshold
Then the device reports water present within 10 seconds

Given the device is idle
When the level input is set one step above the threshold
Then the device reports water present within 10 seconds
```

---

## Timing window

```gherkin
Given the device has just powered on
When the operator holds the select key for 6000 ms before the window closes
Then the device reports service mode within 10 seconds

Given the device has just powered on and the window has closed
When the operator holds the select key for 6000 ms
Then the device reports the normal idle state
```

---

## Fault and recovery

Keep in the fault suite.

```gherkin
Given the device is running
When the overflow input reports an overflow condition
Then the fill output turns off within 5 seconds
And the device reports fault F0000

Given the device reports fault F0000
When the operator clears the fault and resets the device
Then the device is idle with no active fault within 30 seconds
And the next cycle starts normally
```

---

## Mid-transition interruption

```gherkin
Given the device is entering the running state
When a cancel arrives before the transition completes
Then the device reaches the idle state within 60 seconds
And all outputs are off
And no fault is active
```

---

## Manual operator step

```gherkin
Given the device is running
When the operator disconnects mains for 15 seconds and reconnects it
Then the device reports idle within 180 seconds
```

The harness logs the prompt and waits with a bound; it never claims the physical action was automated.

---

## Variant

Prefer explicit scenarios when the count is small:

```gherkin
Scenario: Over-voltage cutoff at the 220 V variant
  Given the device is idle in the 220 V configuration
  When the supply is raised above the 220 V cutoff
  Then the device reports an over-voltage fault within 5 seconds
```

Use an outline only when the behavior is identical and the value set is large:

```gherkin
Scenario Outline: Cutoff at each configured limit
  Given the device is idle in the <variant> configuration
  When the supply exceeds the <variant> cutoff
  Then the device reports an over-voltage fault

  Examples:
    | variant | cutoff |
    | 127 V   | 145    |
    | 220 V   | 253    |
```

---

## Phrases that usually signal a problem

- "and then" inside `When` — two stimuli.
- "eventually", "soon", "after a while" — no bound.
- "should work", "is correct", "as expected" — no oracle.
- "the LED", "the animation", "the beep" — unreadable output.
- "the flag", "the register", "the payload" in the title — transport leak.

---

## Source

From [`skills/bdd-craft/references/gherkin-patterns.md`](https://github.com/isaacgraper/skills/blob/main/skills/bdd-craft/references/gherkin-patterns.md)