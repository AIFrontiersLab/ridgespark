"""Errors raised by DataLoader. They are ``StageError`` subclasses so the
orchestrator applies its standard retry, breaker, and fallback semantics."""

from __future__ import annotations

from full_tuning_vs_adapters.kernel.errors import StageError


class DataloaderError(StageError):
    code = "dataloader_error"

    def __init__(self, message: str, *, retryable: bool = False, details: dict | None = None) -> None:
        super().__init__("dataloader", message, retryable=retryable, details=details)


class DataloaderContractViolation(DataloaderError):
    code = "dataloader_contract_violation"
