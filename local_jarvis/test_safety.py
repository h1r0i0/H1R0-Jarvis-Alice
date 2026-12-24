import unittest
from local_jarvis.safety import ActionGate

class SafetyTests(unittest.TestCase):
    def test_confirmation(self):
        g = ActionGate()
        self.assertFalse(g.allowed("open_app"))
        self.assertTrue(g.allowed("open_app", True))
        self.assertFalse(g.allowed("shell", True))

    def test_stop_and_gaming(self):
        g = ActionGate()
        g.gaming(True)
        self.assertFalse(g.allowed("read_screen", True))
        g.gaming(False)
        self.assertTrue(g.allowed("read_screen", True))
        g.stop()
        g.gaming(False)
        self.assertFalse(g.allowed("read_screen", True))
