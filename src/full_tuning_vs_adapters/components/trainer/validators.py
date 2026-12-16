"""Pre- and post-conditions for Trainer.

Violations are defects, not transient faults, so they are raised as
non-retryable errors and surface as a degraded (or failed, if critical) stage.
"""

from __future__ import annotations

from full_tuning_vs_adapters.components.trainer.config import TrainerConfig
from full_tuning_vs_adapters.components.trainer.errors import TrainerContractViolation
from full_tuning_vs_adapters.components.trainer.models import TrainerInput


def validate_input(ctx, config: TrainerConfig) -> None:
    if len(ctx.candidates) > config.max_input_candidates:
        raise TrainerContractViolation(
            "too many candidates for trainer",
            details={"limit": config.max_input_candidates, "received": len(ctx.candidates)},
        )


def validate_output(ctx, before: TrainerInput, config: TrainerConfig) -> None:
    ids = [c.doc_id for c in ctx.candidates]
    if len(ids) != len(set(ids)):
        raise TrainerContractViolation("duplicate candidate ids after trainer")
    if not config.may_introduce_ids:
        unexpected = set(ids) - set(before.candidate_ids)
        if unexpected:
            raise TrainerContractViolation(
                "trainer introduced unknown candidates", details={"ids": sorted(unexpected)}
            )
    if config.enforce_sorted_output and not ctx.cache_hit:
        scores = [c.score for c in ctx.candidates]
        if scores != sorted(scores, reverse=True):
            raise TrainerContractViolation("trainer produced an unsorted ranking")
