# Cross-model matrix summary

- Status: `complete`
- Transport-valid attempts: 6/6
- Task-complete attempts: 5/6
- Non-completion: North / `afb-v0-002` ended after an agent-selected malformed path triggered a tool permission error; no edit, verification or handoff followed. It remains an intent-to-treat failure.
- Models: opencode/deepseek-v4-flash-free, opencode/north-mini-code-free
- Tasks: afb-v0-002, afb-v0-006, afb-v0-009
- Technical public+hidden passes: 2/6

| Model | Task | Transport | Complete | Public | Hidden | Technical pass | Seconds |
|---|---|---:|---:|---:|---:|---:|---:|
| opencode/deepseek-v4-flash-free | afb-v0-002 | True | True | True | True | True | 36.779 |
| opencode/deepseek-v4-flash-free | afb-v0-006 | True | True | True | False | False | 41.934 |
| opencode/deepseek-v4-flash-free | afb-v0-009 | True | True | True | True | True | 69.753 |
| opencode/north-mini-code-free | afb-v0-002 | True | False | True | False | False | 14.402 |
| opencode/north-mini-code-free | afb-v0-006 | True | True | True | False | False | 25.766 |
| opencode/north-mini-code-free | afb-v0-009 | True | True | True | False | False | 29.574 |

Claim boundary: procedural cross-model evidence only. `2/6` is an intent-to-treat task result, not a model ranking or stable capability estimate. Infrastructure-invalid invocations are separated in `MATRIX_RUN_INDEX.json`; agent non-completions are retained.
