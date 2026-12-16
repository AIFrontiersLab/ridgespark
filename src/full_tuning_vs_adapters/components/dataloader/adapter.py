"""Port and registry adapter for DataLoader.

Interface from the architecture specification: ``load_dataset(path) -> DataLoader``
"""

from __future__ import annotations

from typing import Protocol

from full_tuning_vs_adapters.components.dataloader.config import CONFIG
from full_tuning_vs_adapters.components.dataloader.service import DataloaderService
from full_tuning_vs_adapters.domain.models import PipelineContext

ROLE = CONFIG.role


class DataloaderPort(Protocol):
    """Contract the orchestrator relies on."""

    name: str
    role: str

    def process(self, ctx: PipelineContext) -> None: ...

    def describe(self) -> dict: ...


def build(services) -> DataloaderService:
    return DataloaderService(services)
