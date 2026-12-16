"""ModelFactory.

Abstract factory that instantiates either the Full Tuning model or the Adapter-wrapped model based on configuration.
"""

from full_tuning_vs_adapters.components.modelfactory.adapter import ROLE, build
from full_tuning_vs_adapters.components.modelfactory.config import CONFIG, ModelfactoryConfig
from full_tuning_vs_adapters.components.modelfactory.errors import ModelfactoryError
from full_tuning_vs_adapters.components.modelfactory.service import ModelfactoryService

__all__ = ["CONFIG", "ROLE", "build", "ModelfactoryConfig", "ModelfactoryError", "ModelfactoryService"]
