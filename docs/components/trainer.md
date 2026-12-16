# Trainer

Standardized training loop with early stopping and checkpointing. Enforces the fixed budget constraint by tracking step counts or time.

| Property | Value |
|---|---|
| Stage | `trainer` |
| Role | `budget` |
| Interface | `train(model, dataloader, budget_limit) -> Metrics` |
| Critical | no |
| Source | `src/full_tuning_vs_adapters/components/trainer/` |
| Tests | `tests/unit/components/test_component_trainer.py` |

## Behaviour

Keeps the highest-ranked candidates that fit inside the token budget.

## Contract

- Input is bounded by `max_input_candidates`.
- Output contains no duplicate ids.
- Never introduces candidate ids that were not in its input.
- Ordering is preserved or intentionally changed per role.

## On failure

Run degrades; the answer stage still applies `top_k`.

## Metrics

- `component_trainer_runs_total`
- `component_trainer_candidates_out` (histogram)
- `component_trainer_removed_total`
