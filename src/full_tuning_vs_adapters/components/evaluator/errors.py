"""Errors raised by Evaluator. They are ``StageError`` subclasses so the
orchestrator applies its standard retry, breaker, and fallback semantics."""

from __future__ import annotations

from full_tuning_vs_adapters.kernel.errors import StageError


class EvaluatorError(StageError):
    code = "evaluator_error"

    def __init__(self, message: str, *, retryable: bool = False, details: dict | None = None) -> None:
        super().__init__("evaluator", message, retryable=retryable, details=details)


class EvaluatorContractViolation(EvaluatorError):
    code = "evaluator_contract_violation"
