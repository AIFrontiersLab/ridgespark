# Evaluator

Computes accuracy, F1, and memory usage. Records inference latency.

| Property | Value |
|---|---|
| Stage | `evaluator` |
| Role | `enrich` |
| Interface | `evaluate(model, test_dataloader) -> EvaluationReport` |
| Critical | no |
| Source | `src/full_tuning_vs_adapters/components/evaluator/` |
| Tests | `tests/unit/components/test_component_evaluator.py` |

## Behaviour

Annotates candidates with structural features and collapses exact duplicates.

## Contract

- Input is bounded by `max_input_candidates`.
- Output contains no duplicate ids.
- Never introduces candidate ids that were not in its input.
- Ordering is preserved or intentionally changed per role.

## On failure

Run degrades; candidates continue without annotations.

## Metrics

- `component_evaluator_runs_total`
- `component_evaluator_candidates_out` (histogram)
- `component_evaluator_removed_total`
