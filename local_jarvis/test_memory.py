import tempfile
import unittest
from pathlib import Path
from local_jarvis.memory import Memory

class MemoryTests(unittest.TestCase):
    def test_disabled(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "memory.db"
            m = Memory(p)
            self.assertFalse(m.add("secret"))
            self.assertEqual(m.recent(), [])
            self.assertFalse(p.exists())

    def test_persistence_and_clear(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "memory.db"
            m = Memory(p, True)
            m.add("first")
            m.add("second")
            self.assertEqual(Memory(p, True).recent(), ["second", "first"])
            m.clear()
            self.assertEqual(m.recent(), [])
