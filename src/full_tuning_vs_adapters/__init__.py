"""Full Tuning vs. Adapters: governed reference service.

Full Tuning vs. Adapters architecture

Public entry points:

* ``build_container`` - wire the full object graph from settings.
* ``run`` - execute a single request and return the outcome as a dict.
"""

from full_tuning_vs_adapters.application.pipeline import run
from full_tuning_vs_adapters.container import build_container
from full_tuning_vs_adapters.version import __version__

__all__ = ["__version__", "build_container", "run"]
