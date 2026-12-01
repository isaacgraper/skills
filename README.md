# Skills for QA/SDET and Test Engineers.

Portable testing skills for SDETs, QA engineers, and test engineers: Helping you write, review, and run tests that catch real (even physical) cases.

## Why these skills exist

Agents don't have testing taste.

I've seen agents write tests that pass today but assert the wrong thing — checking a generic status string when a dedicated cycle index exists, sleeping blindly instead of polling a condition, asserting an LED the harness can't read, or hiding three literal steps behind a wrapper keyword so the log becomes unreadable. These small compromises compound into suites that are green but meaningless.

These skills encode the judgment that separates a test suite that *looks* correct from one that *is* correct. They are a side-effect of years of hardware-in-the-loop validation on embedded appliances — where you cannot mock the actuator, the sensor, or the mains, and where a reset in teardown erases the only evidence you had.

AI doesn't replace testing expertise; it amplifies what you can get out of it. So learn to test. It's extremely valuable.

## Install

**Claude Code / OpenCode:**
```bash
# Copy the skills folder into your project or ~/.opencode/skill/
cp -r skills ~/.opencode/skill/testing-skills
```

**Any agent:** Load the `SKILL.md` directly as context:
```
"Follow skills/test-taste/SKILL.md and audit this suite."
```

---

## Reference

- [test-taste](skills/test-taste/SKILL.md) - Auditing an existing suite, choosing a layer, picking an oracle, deciding on a test double.

- [break-the-box](skills/break-the-box/SKILL.md) - Deriving test cases from a spec without reading implementation. Hunting coverage gaps.

- [bdd-craft](skills/bdd-craft/SKILL.md) - Turning a story, spec, or manual procedure into executable `Given/When/Then` scenarios.

- [rf-tests](skills/rf-tests/SKILL.md) - Writing, refactoring, or reviewing a Robot Framework `.robot` suite.

- [rf-keywords](skills/rf-keywords/SKILL.md) - Building a keyword library or custom Python keyword.

- [rf-runs](skills/rf-runs/SKILL.md) - Running suites, selecting subsets, diagnosing why a run failed.

---

## Stay tuned

Watch the repository for new skills and improvements.
