import unittest
from unittest.mock import Mock, patch

import main


class NetworkCheckerTests(unittest.TestCase):
    @patch("main.socket.gethostbyname", return_value="203.0.113.10")
    def test_dns_success(self, _mock_dns):
        self.assertEqual(main.check_dns("example.com"), (True, "203.0.113.10"))

    @patch("main.socket.gethostbyname", side_effect=main.socket.gaierror)
    def test_dns_failure(self, _mock_dns):
        self.assertEqual(main.check_dns("missing.invalid"), (False, "DNS lookup failed"))

    @patch("main.subprocess.run", return_value=Mock(returncode=0))
    def test_ping_success(self, mock_run):
        self.assertEqual(main.check_ping("example.com"), (True, "Ping successful"))
        self.assertFalse(mock_run.call_args.kwargs["check"])

    @patch("main.subprocess.run", side_effect=FileNotFoundError)
    def test_ping_command_missing(self, _mock_run):
        ok, message = main.check_ping("example.com")
        self.assertFalse(ok)
        self.assertIn("not installed", message)

    @patch("main.check_ping", return_value=(True, "Ping successful"))
    @patch("main.check_dns", return_value=(True, "203.0.113.10"))
    def test_diagnose_success(self, _mock_dns, _mock_ping):
        self.assertEqual(main.diagnose("example.com"), 0)


if __name__ == "__main__":
    unittest.main()
