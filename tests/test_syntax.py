import py_compile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TestSyntax(unittest.TestCase):
    def test_scripts_compile(self):
        for rel in ['Model/ml.py', 'Model/earthquake.py']:
            py_compile.compile(str(ROOT / rel), doraise=True)
