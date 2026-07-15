# OpenCode free-model selection — 2026-07-10

The first cached catalog was stale: `minimax-m2.5-free` and `nemotron-3-super-free` returned model/API error events. Those runs were invalidated and retained only as infrastructure evidence.

After `opencode models opencode --refresh --verbose`, the current active zero-cost catalog included:

- `opencode/deepseek-v4-flash-free` — active, input/output/cache cost 0, tool calling, medium reasoning variant.
- `opencode/north-mini-code-free` — active, input/output/cache cost 0, tool calling, code-oriented family, medium reasoning variant.

These are the locked pair for the corrected matrix. The runner removes paid-provider API keys from the child environment and rejects JSON `error` events even when OpenCode exits with code 0.

Observed client version: OpenCode `1.14.28`. “Locked pair” means only that the same two
alias strings and client settings were used inside this session. The aliases are remote
and mutable; no immutable checkpoint digest was exposed, so repeated runs are
diagnostic variability evidence rather than controlled checkpoint replication.
