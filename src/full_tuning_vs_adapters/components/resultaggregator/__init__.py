"""ResultAggregator.

Compares outputs from both strategies and generates a final comparison report.
"""

from full_tuning_vs_adapters.components.resultaggregator.adapter import ROLE, build
from full_tuning_vs_adapters.components.resultaggregator.config import CONFIG, ResultaggregatorConfig
from full_tuning_vs_adapters.components.resultaggregator.errors import ResultaggregatorError
from full_tuning_vs_adapters.components.resultaggregator.service import ResultaggregatorService

__all__ = ["CONFIG", "ROLE", "build", "ResultaggregatorConfig", "ResultaggregatorError", "ResultaggregatorService"]
