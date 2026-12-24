import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from local_jarvis import cli

class ModeTests(unittest.TestCase):
    def test_gaming(self):
        with patch("sys.argv", ["cli"]), patch("local_jarvis.cli.request", return_value={"models":[{"name":"qwen3.5:9b"}]}), patch("builtins.input", side_effect=["/gaming on","hello","/gaming off","hello","/exit"]), patch("local_jarvis.cli.chat", return_value="ok") as chat:
            self.assertEqual(cli.main(), 0)
            self.assertEqual(chat.call_count, 1)

    def test_memory(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/"memory.db"
            with patch("sys.argv", ["cli","--memory",str(p)]), patch("local_jarvis.cli.request", return_value={"models":[{"name":"qwen3.5:9b"}]}), patch("builtins.input", side_effect=["/remember hello","/exit"]):
                self.assertEqual(cli.main(), 0)
            self.assertEqual(cli.Memory(p, True).recent(), ["hello"])
