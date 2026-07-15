# Lessons from the controlled matrix

1. **Execution validity is not task completion.** Provider integrity, terminal handoff
   and behavioral correctness need separate fields. Collapsing them either hides
   operational failures or misattributes provider failures to a model.
2. **Do not reroll non-completions away.** A model-selected invalid path followed by no
   recovery is an observed agent outcome and belongs in the intent-to-treat result.
3. **Public-green seeds make hidden behavior the real signal.** Public 6/6 only proves
   the harness stayed runnable; it cannot distinguish untouched code from a repair.
4. **Plausible path fixes can preserve one invariant and violate another.** Both models
   independently replaced `.name` with `Path(child)` and missed Python's absolute-path
   replacement semantics. `afb-v0-006` reliably exposes F05/F10 in this tiny sample.
5. **Recursive traversal is not a redaction policy.** A solution can recurse correctly
   yet still leak secrets because its key vocabulary is brittle.
6. **The harness itself needs evals.** Exit-0 error events, stale aliases, SQLite host
   failures and ambiguous completion semantics all produced misleading intermediate
   artifacts until fail-closed checks and an adjudication index were added.
7. **Alias-based repeats are diagnostic, not scientific.** Prompt and client settings
   can match while remote routing, stochasticity and checkpoint identity remain
   uncontrolled.
8. **A public case study needs a fresh holdout.** The stored local grader output reveals
   the current hidden assertions, so a release should publish them as disclosed examples
   and retain new private tests for future evaluation.

Future runs use separate disposable public/hidden grading copies, pre/post attempt tree
hashes, strict JSONL validation, exact Cartesian-product checks and independent regrade.
The exact runner source for matrices `002`/`004` was not frozen before execution; that
remains a provenance limitation rather than something to reconstruct after the fact.
