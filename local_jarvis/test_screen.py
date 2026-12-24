import unittest
from local_jarvis.screen import capture_png

class ScreenTests(unittest.TestCase):
    def test_no_consent(self):
        with self.assertRaises(PermissionError):
            capture_png()
        with self.assertRaises(PermissionError):
            capture_png(confirmed=1)
