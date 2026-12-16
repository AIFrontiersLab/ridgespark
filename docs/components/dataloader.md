# DataLoader

Handles tokenization and batching. Shared across both strategies to ensure fair comparison.

| Property | Value |
|---|---|
| Stage | `dataloader` |
| Role | `enrich` |
| Interface | `load_dataset(path) -> DataLoader` |
| Critical | no |
| Source | `src/full_tuning_vs_adapters/components/dataloader/` |
| Tests | `tests/unit/components/test_component_dataloader.py` |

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

- `component_dataloader_runs_total`
- `component_dataloader_candidates_out` (histogram)
- `component_dataloader_removed_total`
