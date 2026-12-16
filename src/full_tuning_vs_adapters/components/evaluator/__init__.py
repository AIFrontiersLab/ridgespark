"""Evaluator.

Computes accuracy, F1, and memory usage. Records inference latency.
"""

from full_tuning_vs_adapters.components.evaluator.adapter import ROLE, build
from full_tuning_vs_adapters.components.evaluator.config import CONFIG, EvaluatorConfig
from full_tuning_vs_adapters.components.evaluator.errors import EvaluatorError
from full_tuning_vs_adapters.components.evaluator.service import EvaluatorService

__all__ = ["CONFIG", "ROLE", "build", "EvaluatorConfig", "EvaluatorError", "EvaluatorService"]
