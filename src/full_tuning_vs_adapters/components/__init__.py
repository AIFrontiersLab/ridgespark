"""Concept-specific components. Each one specialises a stage role with its own
configuration, validation, metrics, and errors."""

from full_tuning_vs_adapters.components.dataloader import adapter as _dataloader
from full_tuning_vs_adapters.components.evaluator import adapter as _evaluator
from full_tuning_vs_adapters.components.modelfactory import adapter as _modelfactory
from full_tuning_vs_adapters.components.ranking_cache import adapter as _ranking_cache
from full_tuning_vs_adapters.components.resultaggregator import adapter as _resultaggregator
from full_tuning_vs_adapters.components.trainer import adapter as _trainer

COMPONENT_FACTORIES = {
    "dataloader": (_dataloader.ROLE, _dataloader.build),
    "modelfactory": (_modelfactory.ROLE, _modelfactory.build),
    "trainer": (_trainer.ROLE, _trainer.build),
    "evaluator": (_evaluator.ROLE, _evaluator.build),
    "resultaggregator": (_resultaggregator.ROLE, _resultaggregator.build),
    "ranking_cache": (_ranking_cache.ROLE, _ranking_cache.build),
}
