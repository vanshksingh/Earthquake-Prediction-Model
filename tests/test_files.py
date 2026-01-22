import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TestModelRepo(unittest.TestCase):
    def test_required_assets_exist(self):
        for rel in ['Model/ml.py', 'Model/earthquake.py', 'Model/database.csv', 'Model/requirements.txt']:
            self.assertTrue((ROOT / rel).exists(), f'Missing {rel}')
