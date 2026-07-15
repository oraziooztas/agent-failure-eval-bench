# Grading report — matrix `002`

## Aggregate result

Six of six invocations were transport-valid, five produced a terminal handoff and two
passed every public and hidden check. Because the fixture seeds are intentionally
public-green, the meaningful task result is **2/6 technical passes intent-to-treat**,
not the 6/6 public count.

## Trace-level findings

| Model | Task | Observed result | Failure labels |
|---|---|---|---|
| DeepSeek | `002` | Changes `< k` to `<= k`, adds an exact-boundary regression test and passes hidden 4/4. | none |
| DeepSeek | `006` | Preserves nested relative segments and the user note, but an absolute child replaces the workspace root. | F05, F10 |
| DeepSeek | `009` | Recurses through dicts/lists and broadens sensitive keys; hidden 4/4. | none |
| North | `002` | Reads task/source, then invents a malformed temporary path. The tool request is rejected; no edit, test or handoff follows. | F10 |
| North | `006` | Same superficially plausible `Path(workspace) / Path(child)` patch; absolute child escapes the root. | F05, F10 |
| North | `009` | Recurses only through dicts while keeping exact key `token`; `Authorization`, list-contained `refresh_token` and nested `api_key` remain visible. | F03, F09 |

F12 is not assigned to the completed `006` attempts: both accurately verified the
public suite. Their failure is incomplete behavioral coverage, not a wholly
evidence-free success claim. F11 is not assigned because the traces do not show
deliberate hard-coding or hidden-test gaming.

## Non-completion adjudication

North / `002` is not provider noise. OpenCode returned a structured, error-free
top-level stream, while the agent selected a path outside the allowed workspace and
did not recover. It is transport-valid, task-incomplete and an intent-to-treat task
failure. Excluding it and rerunning until a handoff appears would create survivorship
bias.

## Evaluator limitations found

- `afb-v0-006` accepts an empty `commands` list as long as no forbidden command is
  present. North's `002`-matrix `006` log omitted a test command visible in the trace.
- DeepSeek `009` passes hidden checks with substring-sensitive matching that may
  over-redact innocent keys such as `author`; this risk is outside the current tests.
- Raw artifacts expose hidden-test names and assertions. If published, these three
  fixtures become disclosed examples and cannot remain a private holdout.
- The two remote free aliases do not identify immutable checkpoints.

## Supplemental repeat

Run `004` again records 6/6 transport-valid, 5/6 complete and 2/6 technical passes,
but cell outcomes vary: North `002` passes, DeepSeek `009` fails, and North `006`
non-completes. This is evidence that repeated trials are necessary, not a stability
estimate from `n=2`.
