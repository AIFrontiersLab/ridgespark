# ModelFactory

Abstract factory that instantiates either the Full Tuning model or the Adapter-wrapped model based on configuration.

| Property | Value |
|---|---|
| Stage name | `modelfactory` |
| Role | `score` |
| Interface | `create_model(strategy: 'full'|'adapter', base_model_id: str) -> Model` |
| Critical | No. A failure degrades the run and downstream fallback restores a safe ordering. |
| Origin | architecture specification |

## Files

| File | Purpose |
|---|---|
| `config.py` | Frozen configuration dataclass and defaults |
| `service.py` | `ModelfactoryService` (role strategy plus contract checks) and metric recording |
| `validators.py` | Pre/post conditions (bounded input, no duplicate or unknown ids, ordering) |
| `models.py` | Input snapshot and per-run report |
| `errors.py` | Component error types (all `StageError` subclasses) |
| `adapter.py` | Port protocol and the factory registered in the stage registry |

## Behaviour

Blends upstream prior scores with query-aware relevance and reorders candidates.

See also [`docs/components/modelfactory.md`](../../../../docs/components/modelfactory.md).
