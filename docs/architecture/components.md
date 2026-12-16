# Components (C4 level 3)

| # | Stage | Role | Critical | Source |
|---|---|---|---|---|
| 1 | `intake` (Intake) | `ingest` | yes | built-in |
| 2 | `corpus_retrieval` (Corpus Retrieval) | `retrieve` | no | built-in |
| 3 | `dataloader` (DataLoader) | `enrich` | no | [component](../components/dataloader.md) |
| 4 | `evaluator` (Evaluator) | `enrich` | no | [component](../components/evaluator.md) |
| 5 | `ranking_cache` (Ranking Cache) | `cache` | no | [component](../components/ranking_cache.md) |
| 6 | `modelfactory` (ModelFactory) | `score` | no | [component](../components/modelfactory.md) |
| 7 | `graceful_fallback` (Graceful Fallback) | `fallback` | no | built-in |
| 8 | `access_policy` (Access Policy) | `policy` | yes | built-in |
| 9 | `trainer` (Trainer) | `budget` | no | [component](../components/trainer.md) |
| 10 | `resultaggregator` (ResultAggregator) | `answer` | yes | [component](../components/resultaggregator.md) |

Each concept component follows the same internal layout so reviewers can navigate
any of them blind: `config.py`, `port.py`, `service.py`, `validators.py`, `models.py`,
`metrics.py`, `errors.py`, `adapter.py`.
