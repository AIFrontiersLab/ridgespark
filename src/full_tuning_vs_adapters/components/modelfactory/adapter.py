"""Port and registry adapter for ModelFactory.

Interface from the architecture specification: ``create_model(strategy: 'full'|'adapter', base_model_id: str) -> Model``
"""

from __future__ import annotations

from typing import Protocol

from full_tuning_vs_adapters.components.modelfactory.config import CONFIG
from full_tuning_vs_adapters.components.modelfactory.service import ModelfactoryService
from full_tuning_vs_adapters.domain.models import PipelineContext

ROLE = CONFIG.role


class ModelfactoryPort(Protocol):
    """Contract the orchestrator relies on."""

    name: str
    role: str

    def process(self, ctx: PipelineContext) -> None: ...

    def describe(self) -> dict: ...


def build(services) -> ModelfactoryService:
    return ModelfactoryService(services)
