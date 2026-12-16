"""Port and registry adapter for Evaluator.

Interface from the architecture specification: ``evaluate(model, test_dataloader) -> EvaluationReport``
"""

from __future__ import annotations

from typing import Protocol

from full_tuning_vs_adapters.components.evaluator.config import CONFIG
from full_tuning_vs_adapters.components.evaluator.service import EvaluatorService
from full_tuning_vs_adapters.domain.models import PipelineContext

ROLE = CONFIG.role


class EvaluatorPort(Protocol):
    """Contract the orchestrator relies on."""

    name: str
    role: str

    def process(self, ctx: PipelineContext) -> None: ...

    def describe(self) -> dict: ...


def build(services) -> EvaluatorService:
    return EvaluatorService(services)
