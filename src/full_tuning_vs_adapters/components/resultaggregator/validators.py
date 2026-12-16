"""Pre- and post-conditions for ResultAggregator.

Violations are defects, not transient faults, so they are raised as
non-retryable errors and surface as a degraded (or failed, if critical) stage.
"""

from __future__ import annotations

from full_tuning_vs_adapters.components.resultaggregator.config import ResultaggregatorConfig
from full_tuning_vs_adapters.components.resultaggregator.errors import ResultaggregatorContractViolation
from full_tuning_vs_adapters.components.resultaggregator.models import ResultaggregatorInput


def validate_input(ctx, config: ResultaggregatorConfig) -> None:
    if len(ctx.candidates) > config.max_input_candidates:
        raise ResultaggregatorContractViolation(
            "too many candidates for resultaggregator",
            details={"limit": config.max_input_candidates, "received": len(ctx.candidates)},
        )


def validate_output(ctx, before: ResultaggregatorInput, config: ResultaggregatorConfig) -> None:
    ids = [c.doc_id for c in ctx.candidates]
    if len(ids) != len(set(ids)):
        raise ResultaggregatorContractViolation("duplicate candidate ids after resultaggregator")
    if not config.may_introduce_ids:
        unexpected = set(ids) - set(before.candidate_ids)
        if unexpected:
            raise ResultaggregatorContractViolation(
                "resultaggregator introduced unknown candidates", details={"ids": sorted(unexpected)}
            )
    if config.enforce_sorted_output and not ctx.cache_hit:
        scores = [c.score for c in ctx.candidates]
        if scores != sorted(scores, reverse=True):
            raise ResultaggregatorContractViolation("resultaggregator produced an unsorted ranking")
