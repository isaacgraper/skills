"""Template for a Robot Framework keyword library.

Copy, rename, delete what you do not need. Every public keyword:
  - has an English name with typed arguments
  - documents the contract and the failure message
  - fails with the observed value, never silently returns
"""

from __future__ import annotations

import time

from robot.api.deco import keyword


class ExampleLibrary:
    """Short description of the boundary this library owns."""

    ROBOT_LIBRARY_SCOPE = "GLOBAL"

    def __init__(self, endpoint: str = "local") -> None:
        self.endpoint = endpoint

    # ------------------------------------------------------------------
    # Public keywords
    # ------------------------------------------------------------------

    @keyword("Device Settles Inside ${minimum} And ${maximum}")
    def device_settles_inside(
        self,
        minimum: float,
        maximum: float,
        settle_seconds: float = 2.0,
        timeout: float = 30.0,
    ) -> float:
        """Wait until the measured value stays inside the band.

        Returns the measured value on success. Raises AssertionError with the
        last observed value and the elapsed time on timeout.

        Does not retry the underlying action; callers own recovery.
        """
        deadline = time.monotonic() + timeout
        inside_since: float | None = None
        observed = float("nan")

        while time.monotonic() < deadline:
            observed = self._read_value()
            if minimum <= observed <= maximum:
                inside_since = inside_since or time.monotonic()
                if time.monotonic() - inside_since >= settle_seconds:
                    return observed
            else:
                inside_since = None
            time.sleep(0.1)

        raise AssertionError(
            f"expected value inside [{minimum}, {maximum}], "
            f"last observed {observed} after {timeout:.0f}s"
        )

    @keyword("Set ${channel} Output To ${state}")
    def set_output(self, channel: str, state: str) -> None:
        """Drive one output to on/off and fail loudly if the call is rejected."""
        normalized = state.strip().lower()
        if normalized not in {"on", "off"}:
            raise ValueError(f"state must be on or off, got {state!r}")
        self._write_output(channel, normalized)

    # ------------------------------------------------------------------
    # Internals — never exposed as keywords
    # ------------------------------------------------------------------

    def _read_value(self) -> float:
        raise NotImplementedError

    def _write_output(self, channel: str, state: str) -> None:
        raise NotImplementedError
