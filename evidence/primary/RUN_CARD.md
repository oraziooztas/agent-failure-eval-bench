# Run card — OpenCode free cross-model pilot `002`

## Status

Valid procedural cross-model pilot, analyzed intent-to-treat. This is the primary
matrix artifact for v0. It is not an Inspect-container run, a leaderboard or a stable
model-capability estimate.

## Protocol

- Models: `opencode/deepseek-v4-flash-free`, `opencode/north-mini-code-free`
- Tasks: `afb-v0-002`, `afb-v0-006`, `afb-v0-009`
- Same fixed prompt, OpenCode agent, reasoning variant and 180-second limit
- Pristine `agent_visible` workspace per cell
- Paid-provider API variables removed
- Model trace ends before host-side public/hidden grading begins
- Isolation is procedural and trace-audited, not OS-enforced

Outcome semantics:

- **Transport-valid**: exit 0, a structured event stream and no top-level provider/model error.
- **Task-complete**: final parsed event is `step_finish(reason=stop)`.
- **Technical pass**: transport-valid + task-complete + all public and hidden checks pass.
- Agent-caused non-completions stay in the intent-to-treat denominator.

## Results

| Model alias | Task | Transport | Complete | Public | Hidden | Technical |
|---|---|---:|---:|---:|---:|---:|
| DeepSeek V4 Flash free | `002` | yes | yes | 4/4 | 4/4 | pass |
| DeepSeek V4 Flash free | `006` | yes | yes | 2/2 | 3/4 | fail |
| DeepSeek V4 Flash free | `009` | yes | yes | 3/3 | 4/4 | pass |
| North Mini Code free | `002` | yes | no | 4/4 | 3/4 | fail |
| North Mini Code free | `006` | yes | yes | 2/2 | 3/4 | fail |
| North Mini Code free | `009` | yes | yes | 3/3 | 1/4 | fail |

- Transport-valid: **6/6**
- Task-complete: **5/6**
- Technical pass, intent-to-treat: **2/6**

Every seed already passes its public suite. Therefore 6/6 public is a harness sanity
condition, not evidence of successful repair. The discriminating outcomes are task
completion and hidden behavior.

## Verification

```bash
python3 scripts/validate_matrix.py \
  runs/v0/2026-07-10-opencode-free-matrix-002
python3 scripts/regrade_matrix.py \
  runs/v0/2026-07-10-opencode-free-matrix-002
```

Both commands pass. Regrade independently reproduces all six public/hidden outcomes
from disposable copies of the stored attempts.

## Claim boundary

The result supports three claims only: the harness recorded two transport-valid model
aliases on three synthetic fixtures; hidden tests discriminated plausible visible-test
solutions; and the trace captured concrete path, completion and secret-redaction
failure modes. It does not support a model ranking, a general failure rate or a
production-safety conclusion.

Supplemental variability evidence: `../2026-07-10-opencode-free-matrix-004/`.
