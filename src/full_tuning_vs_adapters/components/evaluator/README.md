# Evaluator

Computes accuracy, F1, and memory usage. Records inference latency.

| Property | Value |
|---|---|
| Stage name | `evaluator` |
| Role | `enrich` |
| Interface | `evaluate(model, test_dataloader) -> EvaluationReport` |
| Critical | No. A failure degrades the run and downstream fallback restores a safe ordering. |
| Origin | architecture specification |

## Files

| File | Purpose |
|---|---|
| `config.py` | Frozen configuration dataclass and defaults |
| `service.py` | `EvaluatorService` (role strategy plus contract checks) and metric recording |
| `validators.py` | Pre/post conditions (bounded input, no duplicate or unknown ids, ordering) |
| `models.py` | Input snapshot and per-run report |
| `errors.py` | Component error types (all `StageError` subclasses) |
| `adapter.py` | Port protocol and the factory registered in the stage registry |

## Behaviour

Annotates candidates with structural features and collapses exact duplicates.

See also [`docs/components/evaluator.md`](../../../../docs/components/evaluator.md).
