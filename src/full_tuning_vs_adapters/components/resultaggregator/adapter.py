"""Port and registry adapter for ResultAggregator.

Interface from the architecture specification: ``compare(full_metrics, adapter_metrics) -> ComparisonReport``
"""

from __future__ import annotations

from typing import Protocol

from full_tuning_vs_adapters.components.resultaggregator.config import CONFIG
from full_tuning_vs_adapters.components.resultaggregator.service import ResultaggregatorService
from full_tuning_vs_adapters.domain.models import PipelineContext

ROLE = CONFIG.role


class ResultaggregatorPort(Protocol):
    """Contract the orchestrator relies on."""

    name: str
    role: str

    def process(self, ctx: PipelineContext) -> None: ...

    def describe(self) -> dict: ...


def build(services) -> ResultaggregatorService:
    return ResultaggregatorService(services)
