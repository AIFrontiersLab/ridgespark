"""DataLoader.

Handles tokenization and batching. Shared across both strategies to ensure fair comparison.
"""

from full_tuning_vs_adapters.components.dataloader.adapter import ROLE, build
from full_tuning_vs_adapters.components.dataloader.config import CONFIG, DataloaderConfig
from full_tuning_vs_adapters.components.dataloader.errors import DataloaderError
from full_tuning_vs_adapters.components.dataloader.service import DataloaderService

__all__ = ["CONFIG", "ROLE", "build", "DataloaderConfig", "DataloaderError", "DataloaderService"]
