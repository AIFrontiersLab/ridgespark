"""Trainer.

Standardized training loop with early stopping and checkpointing. Enforces the fixed budget constraint by tracking step counts or time.
"""

from full_tuning_vs_adapters.components.trainer.adapter import ROLE, build
from full_tuning_vs_adapters.components.trainer.config import CONFIG, TrainerConfig
from full_tuning_vs_adapters.components.trainer.errors import TrainerError
from full_tuning_vs_adapters.components.trainer.service import TrainerService

__all__ = ["CONFIG", "ROLE", "build", "TrainerConfig", "TrainerError", "TrainerService"]
