"""Static configuration for the ResultAggregator component."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ResultaggregatorConfig:
    name: str = "resultaggregator"
    display_name: str = 'ResultAggregator'
    role: str = "answer"
    interface: str = 'compare(full_metrics, adapter_metrics) -> ComparisonReport'
    responsibility: str = 'Compares outputs from both strategies and generates a final comparison report.'
    max_input_candidates: int = 10_000
    may_introduce_ids: bool = False
    enforce_sorted_output: bool = False


CONFIG = ResultaggregatorConfig()
