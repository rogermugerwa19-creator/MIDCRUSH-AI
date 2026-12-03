"""Regression tests for startup routines deferred by wake-word mode."""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from core.routines.engine import RoutineEngine


class _Host:
    def __init__(self) -> None:
        self.events = []

    def ready(self) -> bool:
        return True

    def idle_seconds(self) -> float:
        return 0.0

    def builtin(self, name: str, options: dict) -> None:
        self.events.append((name, options))

    def log(self, message: str) -> None:
        pass


class StartupWakeTests(unittest.TestCase):
    def _engine(self, directory: str, host: _Host, mono):
        return RoutineEngine(
            Path(directory) / "routines.json",
            host,
            clock=lambda: 1_800_000_000.0,
            mono=mono,
            autostart=False,
        )

    def test_startup_briefing_waits_until_first_wake(self) -> None:
        now = [10.0]
        host = _Host()
        with tempfile.TemporaryDirectory() as directory:
            engine = self._engine(directory, host, lambda: now[0])
            routine = engine.add(
                name="Opening briefing",
                kind="builtin",
                builtin="briefing",
                trigger={"type": "startup"},
                system=True,
            )

            engine.session_started(awake=False)
            engine.tick()
            now[0] = 900.0
            engine.tick()

            self.assertEqual(host.events, [])
            self.assertNotIn(routine["id"], engine._startup_done)

            engine.session_awake()
            engine.tick()

            self.assertEqual(host.events, [("briefing", {})])
            self.assertIn(routine["id"], engine._startup_done)

    def test_startup_briefing_still_runs_when_already_awake(self) -> None:
        host = _Host()
        with tempfile.TemporaryDirectory() as directory:
            engine = self._engine(directory, host, lambda: 10.0)
            engine.add(
                name="Opening briefing",
                kind="builtin",
                builtin="briefing",
                trigger={"type": "startup"},
                system=True,
            )

            engine.session_started(awake=True)
            engine.tick()

            self.assertEqual(host.events, [("briefing", {})])


if __name__ == "__main__":
    unittest.main()
