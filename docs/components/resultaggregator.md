# ResultAggregator

Compares outputs from both strategies and generates a final comparison report.

| Property | Value |
|---|---|
| Stage | `resultaggregator` |
| Role | `answer` |
| Interface | `compare(full_metrics, adapter_metrics) -> ComparisonReport` |
| Critical | yes |
| Source | `src/full_tuning_vs_adapters/components/resultaggregator/` |
| Tests | `tests/unit/components/test_component_resultaggregator.py` |

## Behaviour

Assembles a citation-backed answer, or abstains when evidence is insufficient.

## Contract

- Input is bounded by `max_input_candidates`.
- Output contains no duplicate ids.
- Never introduces candidate ids that were not in its input.
- Ordering is preserved or intentionally changed per role.

## On failure

Run fails with `stage_failure:<name>`.

## Metrics

- `component_resultaggregator_runs_total`
- `component_resultaggregator_candidates_out` (histogram)
- `component_resultaggregator_removed_total`
