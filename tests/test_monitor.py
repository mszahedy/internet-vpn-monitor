import unittest
from unittest.mock import patch, MagicMock

import monitor


class ConnectionCheckTests(unittest.TestCase):
    @patch("monitor.time.time", side_effect=[10.0, 10.125])
    @patch("monitor.urllib.request.urlopen")
    def test_success_returns_online_and_latency_ms(self, mock_urlopen, _mock_time):
        response = MagicMock()
        response.__enter__.return_value = response
        response.__exit__.return_value = False
        mock_urlopen.return_value = response

        status, latency = monitor.check_connection("https://example.com")

        self.assertEqual(status, "ONLINE")
        self.assertEqual(latency, 125.0)
        mock_urlopen.assert_called_once()

    @patch("monitor.urllib.request.urlopen", side_effect=TimeoutError("timed out"))
    def test_failure_returns_offline_without_latency(self, _mock_urlopen):
        status, latency = monitor.check_connection("https://example.com")

        self.assertEqual(status, "OFFLINE")
        self.assertIsNone(latency)


if __name__ == "__main__":
    unittest.main()
