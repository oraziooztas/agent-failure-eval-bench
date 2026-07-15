# OpenCode matrix environment and provenance

## Observed environment

- OpenCode: `1.14.28`
- Python grader runtime: `3.12.13`
- Host: macOS `26.5.2` build `25F84`, `arm64`
- Agent mode: `build --pure`
- Reasoning variant: `medium`
- Wall timeout: `180` seconds per attempt
- Paid-provider variables removed by the runner: `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `GOOGLE_API_KEY`
- Selected aliases: `opencode/deepseek-v4-flash-free`, `opencode/north-mini-code-free`

The saved OpenCode events report `cost: 0` on 46 completion events in each valid
matrix. This is observed run metadata, not a guarantee about future routing or alias
pricing. The two aliases are remote and mutable; an immutable underlying checkpoint
identifier was not available.

## Current post-audit tooling hashes

```text
c4d84e921b55dd2ee6f5662fd3c769288e6f5c29943a53233188895b994a6920  scripts/run_opencode_matrix.py
cbb8b6ad40e3238923122c22c07ac4c5819c4e5361ae0a8eb32ddbf116ac74b4  scripts/validate_matrix.py
133e8ee0e6ad287cc9c0f57d366334c5739aa71892fc17886c2821d4ae097e2f  scripts/regrade_matrix.py
e9da30264a8d237f9d632259e306b08ac9885fc44e9e59a9df7b13c2995635e6  fixtures/v0/fixture_manifest.json
```

These hashes identify the hardened tooling after audit. The exact runner source used
for matrices `002` and `004` was not snapshotted before execution; therefore these
hashes must not be represented as the executed-runner hash. Raw JSONL events,
attempt snapshots and stored test outputs are the primary evidence for those runs.

## Isolation boundary

The live model workspace contained only the `agent_visible` fixture. Trace audit found
no hidden-test access. Original grading was sequenced after the model process and was
host-side, not OS-enforced secrecy. The independent regrader now executes public and
hidden suites against separate disposable copies and verifies the canonical snapshot
tree is unchanged, excluding `__pycache__`, `.pyc` and `.DS_Store`.

Matrix `004` required host permission outside the Codex filesystem sandbox because
OpenCode had to checkpoint its own SQLite state. That host-level difference makes it a
supplemental variability run, not a perfectly matched scientific replicate.
