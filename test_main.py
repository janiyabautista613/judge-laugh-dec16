"""Gate checks for the one-line entry: length, shape, and output."""

import os
import tempfile
import unittest
from unittest import mock

import main


class LineGateTest(unittest.TestCase):
    def test_line_fits_the_gate(self) -> None:
        self.assertGreaterEqual(len(main.LINE), 1)
        self.assertLessEqual(len(main.LINE), 280)
        self.assertTrue(main.LINE.strip())

    def test_line_is_one_sentence_on_one_line(self) -> None:
        self.assertNotIn("\n", main.LINE)
        self.assertTrue(main.LINE.endswith("."))
        # The only periods are the final one and the pair in "a.m.".
        self.assertEqual(main.LINE.count("."), 3)

    def test_main_writes_exactly_the_line(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch.dict(os.environ, {"MAKEFUN_OUTPUT_DIR": tmp}):
                main.main()
            with open(os.path.join(tmp, "entry.txt"), encoding="utf-8") as fh:
                written = fh.read()
        self.assertEqual(written, main.LINE)


if __name__ == "__main__":
    unittest.main()
