---
name: rf-keywords
description: Design and review Robot Framework keyword libraries and custom Python keywords. Use when a suite needs a new keyword, when a keyword should take arguments or return a value, when a local keyword should become a shared library, or when auditing a keyword library for pass-through wrappers, unclear failures, or missing docstrings. Covers the keyword decorator, argument naming, failure messages, and when not to create a library at all.
---

# RF Keywords

A keyword is the vocabulary a suite speaks. Good vocabulary is small, concrete, and fails loudly. Most suites need fewer keywords than their authors think.

## First Question: Does This Need To Be A Keyword?

| Situation | Answer |
| :--- | :--- |
| The body is three literal steps used once | No. Inline it. |
| The same three steps appear in two or more suites | Yes. |
| The step is a technical detail (transport, retry, parsing) | Yes — hide it behind a domain name. |
| The step only renames an existing library keyword | No. That is debt. |
| The step needs a readable failure message | Yes. |

The test is not "does this repeat" but "does naming this thing make the scenario clearer and its failure more useful".

## Anatomy

```python
from robot.api.deco import keyword


@keyword("Device Settles Inside ${minimum} And ${maximum}")
def device_settles_inside(minimum: float, maximum: float) -> bool:
    """Return True once the measured value stays inside the band for 2 s.

    Fails with the observed value so the log shows what actually happened.
    """
    observed = _read_measured_value()
    if not minimum <= observed <= maximum:
        raise AssertionError(
            f"measured {observed}, expected inside [{minimum}, {maximum}]"
        )
    return True
```

Rules:

- **Name it in the language of the problem**, not the transport. `Device Settles Inside 4.5 And 5.5`, not `CheckRegister0x2A`.
- **Use embedded or named arguments** so the call site reads as a sentence.
- **Type the arguments**; Robot validates and converts for you.
- **Docstring is the user documentation.** Say what it proves and what it does not.
- **Return a value the suite can assert on**, or raise with a message that includes the observed value. Never both silently.
- **One responsibility.** A keyword that sets, waits, and asserts is three keywords.

## Failure Messages

The message is the product of the keyword. Write it for someone reading `log.html` at 2 a.m.

```python
raise AssertionError(
    f"expected output {channel} to be off, observed {state} after {elapsed}s"
)
```

Include: what was expected, what was observed, and when. Do not include a stack trace the reader cannot act on.

## Resource Files

- Prefer a Python library for logic, a resource file only for keyword composition.
- A resource file is earned when two or more suites share the same domain phrases.
- Never create a resource file whose only content is one wrapper keyword.
- Keep the resource path relative to the suite file and verify with a dry run.

## Testing the Library

- Every keyword with a branch deserves a unit test in the library's own suite.
- Test the failure path, not only the happy path: assert the exception message contains the observed value.
- Do not test a keyword only through the end-to-end suite; that makes the library's bugs look like product bugs.

## Anti-Patterns

| Smell | Why it hurts | Instead |
| :--- | :--- | :--- |
| `def do_thing()` wrapping one call | No abstraction gained | Call the original |
| `assert_equal(a, b)` | Duplicates a built-in | `Should Be Equal` |
| Keyword that swallows exceptions | Hides the failure | Let it raise; guard at cleanup only |
| Boolean soup (`do(x, True, False, True)`) | Unreadable call site | Named arguments |
| One giant `run_full_test()` | Untestable, unattributable | Split by responsibility |
| Docstring that restates the name | No information | State the contract and the limit |

## Output Contract

This skill produces a keyword library plus its template:

- Start from [`assets/keyword-library-template.py`](assets/keyword-library-template.py).
- **Definition of done:** every public keyword has a decorator name, typed arguments, and a docstring stating the contract and the failure message; no pass-through keywords; the library has at least one test for a failure path; the suite dry run passes with it imported.
