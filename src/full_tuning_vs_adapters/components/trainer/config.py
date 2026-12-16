"""Static configuration for the Trainer component."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class TrainerConfig:
    name: str = "trainer"
    display_name: str = 'Trainer'
    role: str = "budget"
    interface: str = 'train(model, dataloader, budget_limit) -> Metrics'
    responsibility: str = 'Standardized training loop with early stopping and checkpointing. Enforces the fixed budget constraint by tracking step counts or time.'
    max_input_candidates: int = 10_000
    may_introduce_ids: bool = False
    enforce_sorted_output: bool = False


CONFIG = TrainerConfig()
