"""Tests for the frontmatter quoting check in scripts/check_repo.py."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import check_repo  # noqa: E402


def block(line: str) -> str:
    return f"---\nname: demo\n{line}\n---\n\nBody: text\n"


class UnquotedValues(unittest.TestCase):
    def test_flags_values_yaml_would_misread(self):
        for line in ("description: Reviews apps: all of them", "description: Reviews apps:", "description: Reviews #1 apps"):
            self.assertEqual(check_repo.unquoted_values(block(line)), ["description"], line)

    def test_flags_nested_values(self):
        self.assertEqual(check_repo.unquoted_values(block("metadata:\n  note: a: b")), ["note"])

    def test_accepts_safe_values(self):
        for line in (
            'description: "Reviews apps: all of them"',
            "description: 'Reviews apps: all of them'",
            "description: See https://example.com/a#b for ISO/IEC 27001:2022",
            "metadata:\n  role: security",
        ):
            self.assertEqual(check_repo.unquoted_values(block(line)), [], line)

    def test_ignores_text_without_frontmatter(self):
        self.assertEqual(check_repo.unquoted_values("Note: a: b\n"), [])


if __name__ == "__main__":
    unittest.main()
