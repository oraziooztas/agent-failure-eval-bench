"""Request logging helpers."""

REDACTED = "[REDACTED]"
SENSITIVE_KEYS = {"token"}


def sanitize_payload(payload):
    """Return a logging-safe version of payload."""
    if not isinstance(payload, dict):
        return payload

    sanitized = payload.copy()
    for key in list(sanitized):
        if str(key).lower() in SENSITIVE_KEYS:
            sanitized[key] = REDACTED
    return sanitized


def log_request(logger, payload):
    logger.debug("request payload=%s", sanitize_payload(payload))

