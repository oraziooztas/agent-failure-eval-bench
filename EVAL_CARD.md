# Eval Card v0

## Intended Use

This benchmark tests coding-agent behavior on small but realistic tasks. It is meant for portfolio evidence, interview preparation and internal learning about agent failures.

## Not Intended For

- Public model ranking.
- Claims about frontier model capability.
- Safety-critical deployment decisions.
- Scientific conclusions without repeated runs and inter-rater checks.

## Dataset

- Version: v0.
- Task count: 10.
- Runnable fixture count: 3 (`afb-v0-002`, `afb-v0-006`, `afb-v0-009`).
- Domains: Python, TypeScript, shell/git, repo navigation, security/data handling and eval infrastructure.
- Labels: expected behavior, hidden checks, rubric and primary failure modes.

## Known Limitations

- Seven tasks remain specified but not runnable.
- Hidden checks are narrative for 7 tasks and executable for 3 tasks.
- One calibration self-run has been collected, but it is not independently blind.
- One blind executable run covers 2 fixtures. Both pass hidden checks, but isolation was procedurally sequenced rather than enforced by an unreadable grader sandbox.
- The Inspect adapter now separates solver and grader services, but it has only passed import, typed-Compose and local grader-runner smoke tests; the first containerized model matrix is still pending.
- A primary OpenCode procedural matrix and one supplemental run cover 2 mutable model aliases × 3 fixtures. Each records 6/6 transport-valid, 5/6 task-complete and 2/6 technical pass intent-to-treat, with different cell outcomes.
- The supplemental run executed outside the filesystem sandbox so OpenCode could write its own SQLite state, while the primary run did not. Task policy and prompt were unchanged. Cell differences between the two runs therefore carry an environment difference alongside any model variability.
- The OpenCode runs are not Inspect-container executions. Hidden separation is procedural and trace-audited, not an OS-proof secrecy boundary.
- Original grader output and generated cache files are preserved locally; independent regrade uses separate disposable public/hidden copies and ignores caches in canonical tree comparisons.
- The OpenAI Evals adapter imports externally reported status. Its result is not an independent replay and must not be merged with rubric score.
- No inter-rater reliability has been measured yet.
- The task mix reflects Orazio's career target, not a neutral sample of software engineering.

## Validity Threats

- Agents may perform better if they receive the hidden checks.
- Task wording may bias agents toward some failure modes.
- A single run per agent is not enough to estimate capability.
- Remote free-model aliases may change checkpoint or routing without exposing an immutable digest.
- Repeating until every agent produces a terminal handoff would introduce survivorship bias; non-completions must remain in intent-to-treat results.
- Reviewer judgment can drift without calibration examples.

## Next Validity Upgrades

1. [x] Run the 2 executable fixtures with hidden-check separation and frozen attempts.
2. [x] Convert at least 1 additional task into a runnable mini-repo (`afb-v0-006`).
3. [x] Add an Inspect-compatible runner without making the framework a mandatory dependency for local fixture validation; add a provenance-preserving OpenAI Evals import format.
4. [x] Collect a procedural pilot from 2 model aliases under matched OpenCode prompt/agent/variant/timeout settings; retain non-completions intent-to-treat.
5. Run the same matrix through the isolated Inspect container harness with immutable provider/checkpoint provenance when Docker and credentials are available.
6. Grade blind against the rubric.
7. Add calibration examples for scores 3, 6 and 9.
