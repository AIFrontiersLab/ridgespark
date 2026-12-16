"""Static configuration for the ModelFactory component."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ModelfactoryConfig:
    name: str = "modelfactory"
    display_name: str = 'ModelFactory'
    role: str = "score"
    interface: str = "create_model(strategy: 'full'|'adapter', base_model_id: str) -> Model"
    responsibility: str = 'Abstract factory that instantiates either the Full Tuning model or the Adapter-wrapped model based on configuration.'
    max_input_candidates: int = 10_000
    may_introduce_ids: bool = False
    enforce_sorted_output: bool = True


CONFIG = ModelfactoryConfig()
