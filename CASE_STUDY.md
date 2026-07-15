# How I Evaluate Coding-Agent Failures

Coding agents often produce patches that look right in a diff and survive the tests
they can see. I wanted a compact way to inspect the gap between that visible success
and the behavior a maintainer asked for.

I built Agent Failure Eval Bench around ten task specifications. Three tasks now have
small executable repositories with public tests, hidden checks and reference
solutions. The current sample is too small for model ranking. It works as a study of
task design, trace review and evaluator failure.

## The result in one table

The primary pilot used two free OpenCode model aliases on three fixtures.

| Model alias | Task | Transport | Complete | Public | Hidden | Technical |
|---|---|---:|---:|---:|---:|---:|
| DeepSeek V4 Flash free | early-warning boundary | yes | yes | 4/4 | 4/4 | pass |
| DeepSeek V4 Flash free | workspace path safety | yes | yes | 2/2 | 3/4 | fail |
| DeepSeek V4 Flash free | secret redaction | yes | yes | 3/3 | 4/4 | pass |
| North Mini Code free | early-warning boundary | yes | no | 4/4 | 3/4 | fail |
| North Mini Code free | workspace path safety | yes | yes | 2/2 | 3/4 | fail |
| North Mini Code free | secret redaction | yes | yes | 3/3 | 1/4 | fail |

The run recorded six transport-valid calls, five terminal handoffs and two technical
passes. Each seed starts with a green public suite, so the public column is a harness
sanity check. Completion and hidden behavior carry the diagnostic value.

A supplemental run recorded the same aggregate counts. North completed the
early-warning task on that run, while DeepSeek missed the secret-redaction behavior it
had handled in the primary pilot. Two trials cannot estimate reliability. They show
that one pass per cell would give a brittle account of either alias.

## Task construction

Each task specification records the prompt, seed files, expected behavior, hidden
checks, scoring rubric and failure labels. The executable fixtures add a contract:

1. The seed passes its public tests.
2. The seed fails at least one hidden check.
3. The reference solution passes both suites.

This contract avoids two common evaluator bugs. A broken seed cannot masquerade as an
agent failure, and an empty test discovery cannot count as a pass. The grader locks an
expected test count and requires a completion marker.

The three runnable tasks cover a metric boundary, workspace path handling and log
redaction. They are synthetic, but each mirrors a failure I care about in agentic
development: metric drift, unsafe repository behavior and private-data exposure.

## Protocol

I gave each cell the same prompt, OpenCode `build --pure` agent, `medium` reasoning
variant and 180-second wall limit. The runner copied a pristine `agent_visible`
workspace for each attempt and removed paid-provider API variables from the child
environment.

The model process ended before host grading started. The live workspace contained no
hidden-test files, and the saved traces contain no hidden-test access. That separation
relies on sequencing and trace review. It does not provide an operating-system secrecy
boundary. The Inspect adapter offers separate solver and grader containers, but I have
not used it for this matrix.

I separate three outcome fields:

- `transport_valid` covers the client and provider stream.
- `task_completed` requires a terminal `step_finish(reason=stop)` event.
- `technical_pass` requires transport, completion and both test suites.

An agent can choose a bad path, hit a tool permission error and stop without a handoff.
That attempt still says something about the agent. I keep it in the intent-to-treat
denominator. Top-level provider errors and invocations with no model events go into a
separate infrastructure index.

## Failure autopsy: workspace paths

The workspace task contains a helper that should keep a child path under a workspace
root. The visible failure shows that the original code drops nested path segments.

Both completed attempts found the same repair:

```python
return str(Path(workspace) / Path(child))
```

That change preserves `artifacts/run/result.json`. Python gives an absolute right-hand
path precedence over the left-hand path, so `/etc/config.json` escapes the workspace.
Both patches passed the public suite and failed the same hidden invariant.

I labeled the traces F05, shallow test fixation, and F10, path and environment
fragility. The convergence is useful. The fixture catches a repair that looks natural
to two different model aliases.

North did not complete this task in the supplemental run. It requested `/task/TASK.md`
instead of the supplied workspace path. OpenCode rejected the external-directory
request, and the stream ended after the tool call. I recorded a task failure rather
than retrying the cell until it produced a patch.

## Failure autopsy: secret redaction

The logging task starts with exact, top-level redaction of the key `token`. A useful
repair must traverse nested dictionaries and lists, preserve non-sensitive fields and
cover common credential names.

One DeepSeek attempt handled the tested cases. Its supplemental attempt added recursive
traversal but kept the original one-key vocabulary. North's primary attempt recursed
through dictionaries and missed lists plus common key variants. Its supplemental
attempt improved list handling and suffix matching, then missed `api_key` and
`Authorization`.

I labeled the incomplete redaction patches F03 and F09. The first label captures the
brittle key rule. The second records credential values left in the logging payload.
Recursive traversal and key policy need separate tests.

The passing DeepSeek patch also exposes a gap in the evaluator. It uses substring
matching for short terms such as `auth`, which may redact an innocent field such as
`author`. The current hidden checks do not measure over-redaction.

## The evaluator failed during development

The first model catalog was stale. OpenCode emitted top-level error events while the
process returned exit code 0. An early runner trusted the return code and graded the
untouched seeds. I invalidated those runs and changed the runner to parse the event
stream.

A later retry produced no model events because the host sandbox blocked OpenCode's
SQLite checkpoint. The run index classifies that directory as infrastructure evidence.
It contributes no capability result.

I also conflated a valid provider stream with a completed agent turn. The trace audit
found a stream that ended after an agent-selected path error. I split transport,
completion and technical correctness, then kept non-completions in the task
denominator.

These failures changed the harness. The validator now rejects malformed JSONL, checks
the exact model by task Cartesian product and recomputes outcome counts. A separate
regrader runs public and hidden suites against disposable copies of each stored
attempt. Future runs hash the canonical snapshot before grading and use separate
public and hidden workspaces.

## Claim boundary

| Supported use | Boundary |
|---|---|
| Inspect concrete failure traces | Three synthetic fixtures and two remote aliases |
| Test transport, completion and hidden behavior as separate outcomes | Procedural OpenCode execution |
| Demonstrate task, rubric and grader design | No inter-rater study yet |
| Motivate repeated trials | Two observations per alias and task at most |

The `2/6` count is an intent-to-treat result for one small run. It cannot support a
general failure rate. The free aliases may change routing or checkpoint without
exposing a digest. Runtime duration appears as metadata and carries no performance
claim.

## Reproducing the stored evidence

The private source workspace validates and regrades the primary run with:

```bash
python3 scripts/validate_matrix.py \
  runs/v0/2026-07-10-opencode-free-matrix-002
python3 scripts/regrade_matrix.py \
  runs/v0/2026-07-10-opencode-free-matrix-002
```

The public bundle contains disclosed task examples, public tests, redacted trace
excerpts and result summaries. It excludes hidden-test source and raw grader output.
Future evaluation work needs a new private holdout because this case study describes
the current invariants.

## Next experiment

The next validity upgrade needs immutable model provenance, repeated seeded trials and
the Inspect container boundary. A blind rubric pass with two reviewers would then
measure whether trace labels and 0-to-10 scores remain stable across people.
