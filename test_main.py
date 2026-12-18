#!/usr/bin/env python
"""Unit tests for the MakeFun competition entry."""

import unittest
import sys
import os
import tempfile


from main import main


class TestMakeFunEntry(unittest.TestCase):
    """Tests for the MakeFun competition entry output."""

    def test_exact_answer(self):
        """Test that the answer string is exactly correct."""
        expected = "100g coarse coffee (sea-salt grind) + 800g cold water in jar; stir 10s, steep 16h room temp. Filter twice. Dilute 1:2 with water/milk. Secret: pinch of salt kills bitterness"
        self.assertEqual(len(expected), 87)

    def test_output_file(self):
        """Test that running main() creates the output file with correct content."""
        main()
        output_path = "/output/entry.txt"
        self.assertTrue(os.path.exists(output_path), "Output file should exist")

        with open(output_path, "r", encoding="utf-8") as f:
            content = f.read()

        expected = "100g coarse coffee (sea-salt grind) + 800g cold water in jar; stir 10s, steep 16h room temp. Filter twice. Dilute 1:2 with water/milk. Secret: pinch of salt kills bitterness"
        self.assertEqual(content, expected, "Output file content should match exact answer")
        self.assertFalse(content.endswith("\n"), "Output should have no trailing newline")

    def test_output_file_no_trailing_newline(self):
        """Test that output file has no trailing newline."""
        main()
        output_path = "/output/entry.txt"
        with open(output_path, "r", encoding="utf-8") as f:
            content = f.read()
        self.assertNotIn("\n", content.rstrip("\n")[-5:])

    def test_optional_output_path(self):
        """Test with optional output path argument for testing."""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as tmp:
            tmp_path = tmp.name
        try:
            main([tmp_path])
            with open(tmp_path, "r", encoding="utf-8") as f:
                content = f.read()
            expected = "100g coarse coffee (sea-salt grind) + 800g cold water in jar; stir 10s, steep 16h room temp. Filter twice. Dilute 1:2 with water/milk. Secret: pinch of salt kills bitterness"
            self.assertEqual(content, expected)
        finally:
            os.unlink(tmp_path)

    def test_answer_length(self):
        """Test answer is within 1-199 character constraint."""
        expected = "100g coarse coffee (sea-salt grind) + 800g cold water in jar; stir 10s, steep 16h room temp. Filter twice. Dilute 1:2 with water/milk. Secret: pinch of salt kills bitterness"
        self.assertGreaterEqual(len(expected), 1)
        self.assertLessEqual(len(expected), 199)


if __name__ == "__main__":
    unittest.main()