"""Port and registry adapter for Trainer.

Interface from the architecture specification: ``train(model, dataloader, budget_limit) -> Metrics``
"""

from __future__ import annotations

from typing import Protocol

from full_tuning_vs_adapters.components.trainer.config import CONFIG
from full_tuning_vs_adapters.components.trainer.service import TrainerService
from full_tuning_vs_adapters.domain.models import PipelineContext

ROLE = CONFIG.role


class TrainerPort(Protocol):
    """Contract the orchestrator relies on."""

    name: str
    role: str

    def process(self, ctx: PipelineContext) -> None: ...

    def describe(self) -> dict: ...


def build(services) -> TrainerService:
    return TrainerService(services)
