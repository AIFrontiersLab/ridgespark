"""ModelFactory service.

Role: ``score``. Blends upstream prior scores with query-aware relevance and reorders candidates.

Responsibility (from the architecture specification):
    Abstract factory that instantiates either the Full Tuning model or the Adapter-wrapped model based on configuration.

The service specialises :class:`ScoreStage` and wraps it with this
component's contract checks, metrics, and per-run report.
"""

from __future__ import annotations

from full_tuning_vs_adapters.components.modelfactory.config import CONFIG, ModelfactoryConfig
from full_tuning_vs_adapters.components.modelfactory.models import ModelfactoryInput, ModelfactoryReport
from full_tuning_vs_adapters.components.modelfactory.validators import validate_input, validate_output
from full_tuning_vs_adapters.stages.score import ScoreStage

METRIC_PREFIX = "component_modelfactory"
RUNS = f"{METRIC_PREFIX}_runs_total"
CANDIDATES_OUT = f"{METRIC_PREFIX}_candidates_out"
REMOVED = f"{METRIC_PREFIX}_removed_total"


def record_metrics(metrics, report: ModelfactoryReport) -> None:
    if metrics is None:
        return
    metrics.inc(RUNS)
    metrics.observe(CANDIDATES_OUT, report.candidates_out)
    if report.removed:
        metrics.inc(REMOVED, len(report.removed))


class ModelfactoryService(ScoreStage):
    def __init__(self, services, config: ModelfactoryConfig = CONFIG) -> None:
        super().__init__(config.name, services, description=config.responsibility)
        self.config = config

    def process(self, ctx) -> None:
        validate_input(ctx, self.config)
        before = ModelfactoryInput.from_context(ctx)
        super().process(ctx)
        if ctx.halted and not ctx.candidates:
            report = ModelfactoryReport.diff(self.name, before, [], halted=True)
        else:
            validate_output(ctx, before, self.config)
            report = ModelfactoryReport.diff(self.name, before, [c.doc_id for c in ctx.candidates])
        ctx.metadata.setdefault("reports", {})[self.name] = report.to_dict()
        record_metrics(self.services.metrics, report)

    def describe(self) -> dict:
        info = super().describe()
        info.update({"display_name": self.config.display_name, "interface": self.config.interface})
        return info
