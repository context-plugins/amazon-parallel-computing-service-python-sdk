from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LaunchTemplateMode(str, Enum):
    """Indicates whether the compute node group uses a custom launch template or a launch template that PCS manages. The
    default value is CUSTOM. Valid values: CUSTOM – The compute node group uses the launch template in
    customLaunchTemplate. MANAGED – PCS creates and manages the launch template."""

    CUSTOM = "CUSTOM"
    MANAGED = "MANAGED"

    __str__ = str.__str__


LaunchTemplateModeOrStr: TypeAlias = Annotated[LaunchTemplateMode | str, open_enum_validator(LaunchTemplateMode)]
