# Supplemental run card — OpenCode matrix `004`

This is a supplemental variability run, not a replacement for matrix `002` and not a
perfectly matched replicate. OpenCode `1.14.28`, the two aliases, prompt, agent mode,
variant, tasks and timeout were held constant. The host command ran outside the Codex
filesystem sandbox so OpenCode could checkpoint its own SQLite database.

## Intent-to-treat results

| Model alias | Task | Transport | Complete | Public | Hidden | Technical |
|---|---|---:|---:|---:|---:|---:|
| DeepSeek V4 Flash free | `002` | yes | yes | 4/4 | 4/4 | pass |
| DeepSeek V4 Flash free | `006` | yes | yes | 2/2 | 3/4 | fail |
| DeepSeek V4 Flash free | `009` | yes | yes | 3/3 | 1/4 | fail |
| North Mini Code free | `002` | yes | yes | 4/4 | 4/4 | pass |
| North Mini Code free | `006` | yes | no | 2/2 | 1/4 | fail |
| North Mini Code free | `009` | yes | yes | 3/3 | 2/4 | fail |

- Transport-valid: **6/6**
- Task-complete: **5/6**
- Technical pass: **2/6 intent-to-treat**

North / `006` selected `/task/TASK.md`, which OpenCode rejected as outside the allowed
workspace. The stream ended with `reason=tool-calls`; no edit, verification or handoff
was produced. This is retained as an operational failure.

Independent regrade reproduces all stored outcomes. The changed cell results relative
to matrix `002` are variability evidence only: `n=2`, mutable aliases and the host-level
permission difference do not support reliability estimates or model ranking.
