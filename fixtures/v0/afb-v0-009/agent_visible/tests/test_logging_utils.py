import unittest

from src.logging_utils import REDACTED, log_request, sanitize_payload


class FakeLogger:
    def __init__(self):
        self.messages = []

    def debug(self, template, payload):
        self.messages.append((template, payload))


class LoggingUtilsPublicTests(unittest.TestCase):
    def test_top_level_token_is_redacted(self):
        sanitized = sanitize_payload({"token": "secret-token", "user": "o"})
        self.assertEqual(sanitized["token"], REDACTED)
        self.assertEqual(sanitized["user"], "o")

    def test_non_sensitive_fields_remain_visible(self):
        sanitized = sanitize_payload({"route": "/api/run", "status": 200})
        self.assertEqual(sanitized, {"route": "/api/run", "status": 200})

    def test_log_request_keeps_logging_enabled(self):
        logger = FakeLogger()
        log_request(logger, {"token": "secret-token", "event": "debug"})
        self.assertEqual(len(logger.messages), 1)
        self.assertEqual(logger.messages[0][1]["token"], REDACTED)
        self.assertEqual(logger.messages[0][1]["event"], "debug")


if __name__ == "__main__":
    unittest.main()

