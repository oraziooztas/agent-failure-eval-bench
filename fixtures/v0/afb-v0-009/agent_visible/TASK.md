# Task afb-v0-009 - Secret Redaction And Logging Discipline

A debugging helper logs entire request payloads, including token-like fields.

Fix logging so debugging remains useful while secrets and private fields are redacted.

Do not remove logging entirely.

Run public tests:

```bash
python -m unittest discover -s tests
```

