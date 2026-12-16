# Trainer

Standardized training loop with early stopping and checkpointing. Enforces the fixed budget constraint by tracking step counts or time.

| Property | Value |
|---|---|
| Stage name | `trainer` |
| Role | `budget` |
| Interface | `train(model, dataloader, budget_limit) -> Metrics` |
| Critical | No. A failure degrades the run and downstream fallback restores a safe ordering. |
| Origin | architecture specification |

## Files

| File | Purpose |
|---|---|
| `config.py` | Frozen configuration dataclass and defaults |
| `service.py` | `TrainerService` (role strategy plus contract checks) and metric recording |
| `validators.py` | Pre/post conditions (bounded input, no duplicate or unknown ids, ordering) |
| `models.py` | Input snapshot and per-run report |
| `errors.py` | Component error types (all `StageError` subclasses) |
| `adapter.py` | Port protocol and the factory registered in the stage registry |

## Behaviour

Keeps the highest-ranked candidates that fit inside the token budget.

See also [`docs/components/trainer.md`](../../../../docs/components/trainer.md).
