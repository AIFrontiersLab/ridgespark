"""Static configuration for the DataLoader component."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class DataloaderConfig:
    name: str = "dataloader"
    display_name: str = 'DataLoader'
    role: str = "enrich"
    interface: str = 'load_dataset(path) -> DataLoader'
    responsibility: str = 'Handles tokenization and batching. Shared across both strategies to ensure fair comparison.'
    max_input_candidates: int = 10_000
    may_introduce_ids: bool = False
    enforce_sorted_output: bool = False


CONFIG = DataloaderConfig()
