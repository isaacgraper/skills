# About

## Origin

These skills were extracted from years of hardware-in-the-loop validation on embedded appliances — where you cannot mock the actuator, the sensor, or the mains, and where a reset in teardown erases the only evidence you had.

They are a side-effect of learning what makes a test suite trustworthy versus one that merely passes.

## Philosophy

- **Judgment over automation.** AI doesn't replace testing expertise; it amplifies what you can get out of it.
- **Observable over internal.** Assert what the product exposes, not what the code does.
- **Evidence survives.** The test body must prove the outcome before teardown destroys it.
- **Triage before fix.** Classify every failure as product, test-design, or harness — write it down.
- **One behavior, one test.** If the name needs "and", split it.

## License

MIT License — see [LICENSE](https://github.com/isaacgraper/skills/blob/main/LICENSE) for details.

## Contributing

Issues and PRs welcome. The skills are intentionally opinionated; changes should preserve the judgment they encode.

## Repository

<https://github.com/isaacgraper/skills>