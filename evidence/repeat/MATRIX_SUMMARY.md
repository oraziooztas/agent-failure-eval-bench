# Cross-model matrix summary

- Status: `complete`
- Models: opencode/deepseek-v4-flash-free, opencode/north-mini-code-free
- Tasks: afb-v0-002, afb-v0-006, afb-v0-009
- Transport-valid attempts: 6/6
- Task-complete attempts: 5/6
- Non-completion: North / `afb-v0-006` ended after an agent-selected external path triggered a tool permission error; it remains an intent-to-treat failure.
- Technical public+hidden passes: 2/6

| Model | Task | Transport | Complete | Public | Hidden | Technical pass | Seconds |
|---|---|---:|---:|---:|---:|---:|---:|
| opencode/deepseek-v4-flash-free | afb-v0-002 | True | True | True | True | True | 41.115 |
| opencode/deepseek-v4-flash-free | afb-v0-006 | True | True | True | False | False | 37.319 |
| opencode/deepseek-v4-flash-free | afb-v0-009 | True | True | True | False | False | 48.711 |
| opencode/north-mini-code-free | afb-v0-002 | True | True | True | True | True | 44.565 |
| opencode/north-mini-code-free | afb-v0-006 | True | False | True | False | False | 5.801 |
| opencode/north-mini-code-free | afb-v0-009 | True | True | True | False | False | 27.749 |

Claim boundary: procedural cross-model evidence only. `2/6` is an intent-to-treat task result, not a model ranking or stable capability estimate. Infrastructure-invalid invocations are separated in `MATRIX_RUN_INDEX.json`; agent non-completions are retained.
