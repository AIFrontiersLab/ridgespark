# ModelFactory

Abstract factory that instantiates either the Full Tuning model or the Adapter-wrapped model based on configuration.

| Property | Value |
|---|---|
| Stage | `modelfactory` |
| Role | `score` |
| Interface | `create_model(strategy: 'full'|'adapter', base_model_id: str) -> Model` |
| Critical | no |
| Source | `src/full_tuning_vs_adapters/components/modelfactory/` |
| Tests | `tests/unit/components/test_component_modelfactory.py` |

## Behaviour

Blends upstream prior scores with query-aware relevance and reorders candidates.

## Contract

- Input is bounded by `max_input_candidates`.
- Output contains no duplicate ids.
- Never introduces candidate ids that were not in its input.
- Output is sorted by descending score.

## On failure

Run degrades; fallback restores upstream prior order.

## Metrics

- `component_modelfactory_runs_total`
- `component_modelfactory_candidates_out` (histogram)
- `component_modelfactory_removed_total`
