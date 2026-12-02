"""Regression tests for the standalone validator."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from verify_docstrings import inspect_source


class ValidatorTests(unittest.TestCase):
    """Exercise valid and invalid docstring positions."""

    def test_positions(self):
        cases = [
            ('class A:\n    pass\n    """wrong"""', 1),
            ('class A:\n    """right"""', 0),
            ('def f():\n    return 1\n    """wrong"""', 1),
            ('async def f():\n    """right"""\n    return 1', 0),
            ('import os\n"""wrong"""', 1),
            ('"""module"""\n"""duplicate"""', 1),
            ('class A:\n    def f(self):\n        """right"""', 0),
            ('x = "ordinary string"', 0),
            ('if True:\n    """wrong"""', 1),
        ]
        for source, count in cases:
            with self.subTest(source=source):
                self.assertEqual(len(inspect_source(source, "test.py")), count)

    def test_public(self):
        self.assertEqual(
            len(inspect_source('"""module"""\nclass A: pass', "test.py", True)), 1
        )

    def test_syntax(self):
        with self.assertRaises(SyntaxError):
            inspect_source("def broken(", "test.py")


if __name__ == "__main__":
    unittest.main()
