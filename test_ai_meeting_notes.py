import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ai_meeting_notes as m
class T(unittest.TestCase):
    def test_notes(self):
        got = m.notes(["Decision: ship Friday", "Owner: Ada", "Question: who tests?"])
        self.assertEqual(got["owner"], "Ada")
        self.assertEqual(got["decisions"], ["ship Friday"])
    def test_missing(self):
        with self.assertRaises(ValueError):
            m.notes(["Decision: ship", "Owner: Ada"])
    def test_blank_owner(self):
        with self.assertRaises(ValueError):
            m.notes(["Decision: ship", "Owner: ", "Question: who"])
