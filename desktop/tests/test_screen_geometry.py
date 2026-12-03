"""Fast, platform-independent regression tests for MIDCRUSH AI screen geometry."""
from __future__ import annotations

import unittest

from core import screenview


class MonitorSelectionTests(unittest.TestCase):
    def setUp(self) -> None:
        self.primary = {"left": 0, "top": 0, "width": 1920, "height": 1080}
        self.right = {"left": 1920, "top": -180, "width": 2560, "height": 1440}
        self.left = {"left": -1600, "top": 0, "width": 1600, "height": 900}

    def test_selects_monitor_containing_foreground_window(self) -> None:
        selected = screenview._select_monitor(
            [self.primary, self.right],
            (2100, 0, 1200, 800),
        )
        self.assertEqual(selected, self.right)

    def test_selects_monitor_with_negative_origin(self) -> None:
        selected = screenview._select_monitor(
            [self.primary, self.left],
            (-1500, 100, 900, 600),
        )
        self.assertEqual(selected, self.left)

    def test_falls_back_to_primary_without_a_window_rect(self) -> None:
        selected = screenview._select_monitor(
            [self.primary, self.right],
            (0, 0, 0, 0),
        )
        self.assertEqual(selected, self.primary)

    def test_empty_monitor_list_returns_no_monitor(self) -> None:
        selected = screenview._select_monitor([], (0, 0, 0, 0))
        self.assertEqual(selected, screenview._NO_MONITOR)


class ImageToScreenTests(unittest.TestCase):
    def test_maps_local_image_pixels_to_secondary_monitor(self) -> None:
        monitor = {"left": 1920, "top": -180, "width": 2560, "height": 1440}
        self.assertEqual(
            screenview.image_to_screen(1200, 500, monitor, 2.0),
            (2520, 70),
        )

    def test_maps_hidpi_image_pixels_from_negative_origin(self) -> None:
        monitor = {"left": -1920, "top": 0, "width": 1920, "height": 1080}
        self.assertEqual(
            screenview.image_to_screen(600, 300, monitor, 1.5),
            (-1520, 200),
        )

    def test_rejects_invalid_image_scale(self) -> None:
        monitor = {"left": 0, "top": 0, "width": 1920, "height": 1080}
        with self.assertRaises(ValueError):
            screenview.image_to_screen(10, 10, monitor, 0)


if __name__ == "__main__":
    unittest.main()
