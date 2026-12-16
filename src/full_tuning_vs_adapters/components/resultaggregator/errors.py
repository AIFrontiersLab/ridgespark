"""Errors raised by ResultAggregator. They are ``StageError`` subclasses so the
orchestrator applies its standard retry, breaker, and fallback semantics."""

from __future__ import annotations

from full_tuning_vs_adapters.kernel.errors import StageError


class ResultaggregatorError(StageError):
    code = "resultaggregator_error"

    def __init__(self, message: str, *, retryable: bool = False, details: dict | None = None) -> None:
        super().__init__("resultaggregator", message, retryable=retryable, details=details)


class ResultaggregatorContractViolation(ResultaggregatorError):
    code = "resultaggregator_contract_violation"
