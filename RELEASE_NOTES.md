# Release notes: v0.1.0-rc1

## Included

- Ten validated coding-agent task specifications.
- Three executable, public-green and hidden-red fixture seeds.
- Failure taxonomy F01 through F13 and a 10-point review rubric. The v0 tasks and
  stored runs use F01 through F12; F13 is an unscored extension.
- Primary two-model, three-task procedural matrix.
- Supplemental variability run.
- Intent-to-treat outcome schema for transport, completion and technical pass.
- Strict matrix validator and disposable-copy regrader in the private source workspace.
- Redacted public-bundle exporter with an allow-list and hash manifest.

## Primary evidence

- Transport-valid: 6/6.
- Task-complete: 5/6.
- Technical pass: 2/6 intent-to-treat.

The supplemental run records the same aggregate counts with different task-level
outcomes.

## Release boundary

This release candidate is public at
`https://github.com/oraziooztas/agent-failure-eval-bench`. The public exporter omits
hidden tests, raw grader output, session identifiers, absolute user paths and cache
files. The three v0 fixtures are disclosed examples. Future unseen evaluation requires
a new holdout.

## Known limitations

- Three runnable fixtures.
- Mutable remote aliases without checkpoint digests.
- Procedural OpenCode separation for the model matrices.
- No blind inter-rater reliability measurement.
- Exact runner source for matrices `002` and `004` was not frozen before execution.
