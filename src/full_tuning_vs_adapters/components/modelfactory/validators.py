"""Pre- and post-conditions for ModelFactory.

Violations are defects, not transient faults, so they are raised as
non-retryable errors and surface as a degraded (or failed, if critical) stage.
"""

from __future__ import annotations

from full_tuning_vs_adapters.components.modelfactory.config import ModelfactoryConfig
from full_tuning_vs_adapters.components.modelfactory.errors import ModelfactoryContractViolation
from full_tuning_vs_adapters.components.modelfactory.models import ModelfactoryInput


def validate_input(ctx, config: ModelfactoryConfig) -> None:
    if len(ctx.candidates) > config.max_input_candidates:
        raise ModelfactoryContractViolation(
            "too many candidates for modelfactory",
            details={"limit": config.max_input_candidates, "received": len(ctx.candidates)},
        )


def validate_output(ctx, before: ModelfactoryInput, config: ModelfactoryConfig) -> None:
    ids = [c.doc_id for c in ctx.candidates]
    if len(ids) != len(set(ids)):
        raise ModelfactoryContractViolation("duplicate candidate ids after modelfactory")
    if not config.may_introduce_ids:
        unexpected = set(ids) - set(before.candidate_ids)
        if unexpected:
            raise ModelfactoryContractViolation(
                "modelfactory introduced unknown candidates", details={"ids": sorted(unexpected)}
            )
    if config.enforce_sorted_output and not ctx.cache_hit:
        scores = [c.score for c in ctx.candidates]
        if scores != sorted(scores, reverse=True):
            raise ModelfactoryContractViolation("modelfactory produced an unsorted ranking")
