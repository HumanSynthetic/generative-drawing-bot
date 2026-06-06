from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from src.behaviors import SessionConfig
from src.export import export_ppm, export_svg
from src.generator import generate_session


class GenerativeDrawingBotTests(unittest.TestCase):
    def test_seeded_sessions_are_deterministic(self) -> None:
        config = SessionConfig(seed=42, steps=40, width=200, height=120)
        first = generate_session(config)
        second = generate_session(config)
        self.assertEqual(first.behaviors, second.behaviors)
        self.assertEqual(first.segments[:10], second.segments[:10])

    def test_segments_match_requested_step_count(self) -> None:
        config = SessionConfig(seed=7, steps=25, width=200, height=120)
        session = generate_session(config)
        self.assertEqual(len(session.segments), 25)

    def test_session_stays_within_canvas_bounds(self) -> None:
        config = SessionConfig(seed=9, steps=120, width=200, height=120)
        session = generate_session(config)
        half_width = session.width / 2
        half_height = session.height / 2
        for segment in session.segments:
            self.assertLessEqual(abs(segment.x1), half_width)
            self.assertLessEqual(abs(segment.x2), half_width)
            self.assertLessEqual(abs(segment.y1), half_height)
            self.assertLessEqual(abs(segment.y2), half_height)

    def test_svg_and_ppm_exports_write_files(self) -> None:
        config = SessionConfig(seed=12, steps=15, width=120, height=80)
        session = generate_session(config)
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            svg_path = export_svg(session, root / "session.svg")
            ppm_path = export_ppm(session, root / "session.ppm")
            self.assertTrue(svg_path.exists())
            self.assertTrue(ppm_path.exists())
            self.assertIn("<svg", svg_path.read_text(encoding="utf-8"))
            self.assertTrue(ppm_path.read_text(encoding="utf-8").startswith("P3"))


if __name__ == "__main__":
    unittest.main()
