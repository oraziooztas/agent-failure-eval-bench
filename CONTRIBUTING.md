# Contributing

Contributions should improve task validity or evaluator reliability.

## Task contract

Each executable task needs:

1. An agent-visible seed with a green public suite.
2. At least one failing hidden invariant in the seed.
3. A reference solution that passes both suites.
4. Expected test counts and completion markers.
5. A task spec with scope, failure labels and behaviors that should receive no credit.

## Run evidence

Save the model alias, client version, prompt, limits, raw trace and exact attempt
snapshot. Record transport validity, terminal completion and technical pass as separate
fields. Keep timeouts and agent-caused non-completions in intent-to-treat task results.

## Pull requests

Describe the validity threat your change addresses. Add or update deterministic tests.
Do not include provider keys, private repositories, user data or raw traces that contain
local identifiers.
