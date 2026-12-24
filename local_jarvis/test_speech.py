import unittest
from unittest.mock import patch
from local_jarvis import speech

class SpeechTests(unittest.TestCase):
    @patch("local_jarvis.speech.subprocess.run")
    def test_disabled(self, run):
        self.assertFalse(speech.speak("hello"))
        run.assert_not_called()

    @patch("local_jarvis.speech.os.name", "nt")
    @patch("local_jarvis.speech.subprocess.run")
    def test_literal_text(self, run):
        value = "'; exit; #"
        self.assertTrue(speech.speak(value, True))
        args, kwargs = run.call_args
        self.assertNotIn(value, args[0][-1])
        self.assertEqual(kwargs["env"]["H1R0_SPEECH_TEXT"], value)
        self.assertTrue(kwargs["check"])
