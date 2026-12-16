"""Static configuration for the Evaluator component."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class EvaluatorConfig:
    name: str = "evaluator"
    display_name: str = 'Evaluator'
    role: str = "enrich"
    interface: str = 'evaluate(model, test_dataloader) -> EvaluationReport'
    responsibility: str = 'Computes accuracy, F1, and memory usage. Records inference latency.'
    max_input_candidates: int = 10_000
    may_introduce_ids: bool = False
    enforce_sorted_output: bool = False


CONFIG = EvaluatorConfig()
