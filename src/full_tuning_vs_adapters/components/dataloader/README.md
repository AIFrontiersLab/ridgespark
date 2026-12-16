# DataLoader

Handles tokenization and batching. Shared across both strategies to ensure fair comparison.

| Property | Value |
|---|---|
| Stage name | `dataloader` |
| Role | `enrich` |
| Interface | `load_dataset(path) -> DataLoader` |
| Critical | No. A failure degrades the run and downstream fallback restores a safe ordering. |
| Origin | architecture specification |

## Files

| File | Purpose |
|---|---|
| `config.py` | Frozen configuration dataclass and defaults |
| `service.py` | `DataloaderService` (role strategy plus contract checks) and metric recording |
| `validators.py` | Pre/post conditions (bounded input, no duplicate or unknown ids, ordering) |
| `models.py` | Input snapshot and per-run report |
| `errors.py` | Component error types (all `StageError` subclasses) |
| `adapter.py` | Port protocol and the factory registered in the stage registry |

## Behaviour

Annotates candidates with structural features and collapses exact duplicates.

See also [`docs/components/dataloader.md`](../../../../docs/components/dataloader.md).
