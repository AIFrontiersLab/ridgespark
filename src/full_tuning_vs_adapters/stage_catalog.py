"""Stage catalog for Full Tuning vs. Adapters.

Declares the default stage order and registers every built-in and component stage
with the plugin registry. Imports of stage classes are deferred so configuration
modules can read ``DEFAULT_STAGE_ORDER`` without import cycles.
"""

from __future__ import annotations

DEFAULT_STAGE_ORDER = [
    "intake",
    "corpus_retrieval",
    "dataloader",
    "evaluator",
    "ranking_cache",
    "modelfactory",
    "graceful_fallback",
    "access_policy",
    "trainer",
    "resultaggregator",
]

BUILTINS = {
    "intake": "ingest",
    "corpus_retrieval": "retrieve",
    "relevance_scoring": "score",
    "access_policy": "policy",
    "graceful_fallback": "fallback",
    "answer_assembly": "answer",
}

COMPONENTS = [
    {"name": 'DataLoader', "slug": "dataloader", "role": "enrich", "origin": "spec"},
    {"name": 'ModelFactory', "slug": "modelfactory", "role": "score", "origin": "spec"},
    {"name": 'Trainer', "slug": "trainer", "role": "budget", "origin": "spec"},
    {"name": 'Evaluator', "slug": "evaluator", "role": "enrich", "origin": "spec"},
    {"name": 'ResultAggregator', "slug": "resultaggregator", "role": "answer", "origin": "spec"},
    {"name": 'Ranking Cache', "slug": "ranking_cache", "role": "cache", "origin": "padded"},
]


def register_all(registry) -> None:
    from full_tuning_vs_adapters.components import COMPONENT_FACTORIES
    from full_tuning_vs_adapters.stages import ROLE_CLASSES

    for name, role in BUILTINS.items():
        cls = ROLE_CLASSES[role]
        registry.register(name, role, lambda services, cls=cls, name=name: cls(name, services), source="builtin")
    for name, (role, factory) in COMPONENT_FACTORIES.items():
        registry.register(name, role, factory, source="component")
