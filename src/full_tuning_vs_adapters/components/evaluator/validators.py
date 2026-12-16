"""Pre- and post-conditions for Evaluator.

Violations are defects, not transient faults, so they are raised as
non-retryable errors and surface as a degraded (or failed, if critical) stage.
"""

from __future__ import annotations

from full_tuning_vs_adapters.components.evaluator.config import EvaluatorConfig
from full_tuning_vs_adapters.components.evaluator.errors import EvaluatorContractViolation
from full_tuning_vs_adapters.components.evaluator.models import EvaluatorInput


def validate_input(ctx, config: EvaluatorConfig) -> None:
    if len(ctx.candidates) > config.max_input_candidates:
        raise EvaluatorContractViolation(
            "too many candidates for evaluator",
            details={"limit": config.max_input_candidates, "received": len(ctx.candidates)},
        )


def validate_output(ctx, before: EvaluatorInput, config: EvaluatorConfig) -> None:
    ids = [c.doc_id for c in ctx.candidates]
    if len(ids) != len(set(ids)):
        raise EvaluatorContractViolation("duplicate candidate ids after evaluator")
    if not config.may_introduce_ids:
        unexpected = set(ids) - set(before.candidate_ids)
        if unexpected:
            raise EvaluatorContractViolation(
                "evaluator introduced unknown candidates", details={"ids": sorted(unexpected)}
            )
    if config.enforce_sorted_output and not ctx.cache_hit:
        scores = [c.score for c in ctx.candidates]
        if scores != sorted(scores, reverse=True):
            raise EvaluatorContractViolation("evaluator produced an unsorted ranking")
