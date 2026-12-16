"""Pre- and post-conditions for DataLoader.

Violations are defects, not transient faults, so they are raised as
non-retryable errors and surface as a degraded (or failed, if critical) stage.
"""

from __future__ import annotations

from full_tuning_vs_adapters.components.dataloader.config import DataloaderConfig
from full_tuning_vs_adapters.components.dataloader.errors import DataloaderContractViolation
from full_tuning_vs_adapters.components.dataloader.models import DataloaderInput


def validate_input(ctx, config: DataloaderConfig) -> None:
    if len(ctx.candidates) > config.max_input_candidates:
        raise DataloaderContractViolation(
            "too many candidates for dataloader",
            details={"limit": config.max_input_candidates, "received": len(ctx.candidates)},
        )


def validate_output(ctx, before: DataloaderInput, config: DataloaderConfig) -> None:
    ids = [c.doc_id for c in ctx.candidates]
    if len(ids) != len(set(ids)):
        raise DataloaderContractViolation("duplicate candidate ids after dataloader")
    if not config.may_introduce_ids:
        unexpected = set(ids) - set(before.candidate_ids)
        if unexpected:
            raise DataloaderContractViolation(
                "dataloader introduced unknown candidates", details={"ids": sorted(unexpected)}
            )
    if config.enforce_sorted_output and not ctx.cache_hit:
        scores = [c.score for c in ctx.candidates]
        if scores != sorted(scores, reverse=True):
            raise DataloaderContractViolation("dataloader produced an unsorted ranking")
