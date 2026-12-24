import unittest
from local_jarvis.cli import NoRedirect, request

class TransportTests(unittest.TestCase):
    def test_reject_unknown_endpoint(self):
        with self.assertRaises(ValueError):
            request("/other")

    def test_no_redirect(self):
        self.assertIsNone(NoRedirect().redirect_request(None, None, 302, "", {}, "https://example.com"))
