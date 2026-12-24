import unittest
from unittest.mock import patch
from local_jarvis import cli

class ChatTests(unittest.TestCase):
    @patch("local_jarvis.cli.request")
    def test_unload_after_response(self, request):
        request.return_value = {"message": {"content": "Привет"}}
        messages = [{"role": "user", "content": "Привет"}]
        self.assertEqual(cli.chat("test", messages), "Привет")
        request.assert_called_once_with("/api/chat", {"model": "test", "messages": messages, "stream": False, "keep_alive": 0})

    @patch("local_jarvis.cli.request")
    def test_missing_model(self, request):
        request.return_value = {"models": []}
        with patch("sys.argv", ["cli", "--model", "missing"]):
            self.assertEqual(cli.main(), 1)

if __name__ == "__main__":
    unittest.main()
