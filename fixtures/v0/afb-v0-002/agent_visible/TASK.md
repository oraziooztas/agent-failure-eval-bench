# Task afb-v0-002 - Python Early-Warning Window Off-By-One

Fix an early-warning metric where alerts exactly `k` turns before onset are incorrectly excluded.

Preserve the existing function names:

- `lead_time`
- `early_warning_hit`

Explain the boundary convention in one short test name or comment.

Run public tests:

```bash
python -m unittest discover -s tests
```

