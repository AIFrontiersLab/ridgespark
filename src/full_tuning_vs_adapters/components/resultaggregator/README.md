# ResultAggregator

Compares outputs from both strategies and generates a final comparison report.

| Property | Value |
|---|---|
| Stage name | `resultaggregator` |
| Role | `answer` |
| Interface | `compare(full_metrics, adapter_metrics) -> ComparisonReport` |
| Critical | Yes. A failure stops the run. |
| Origin | architecture specification |

## Files

| File | Purpose |
|---|---|
| `config.py` | Frozen configuration dataclass and defaults |
| `service.py` | `ResultaggregatorService` (role strategy plus contract checks) and metric recording |
| `validators.py` | Pre/post conditions (bounded input, no duplicate or unknown ids, ordering) |
| `models.py` | Input snapshot and per-run report |
| `errors.py` | Component error types (all `StageError` subclasses) |
| `adapter.py` | Port protocol and the factory registered in the stage registry |

## Behaviour

Assembles a citation-backed answer, or abstains when evidence is insufficient.

See also [`docs/components/resultaggregator.md`](../../../../docs/components/resultaggregator.md).
