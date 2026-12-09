from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LaunchTemplateModeUpdateComputeNodeGroupRequest(str, Enum):
    """Specifies whether the compute node group uses a custom launch template or a launch template that PCS manages.
    Omit this value to keep the current mode. Valid values: CUSTOM – Use a custom launch template. To switch from
    MANAGED, also provide customLaunchTemplate. If the compute node group already uses CUSTOM and you omit
    customLaunchTemplate, the existing launch template is unchanged. MANAGED – Use a launch template created and managed
    by PCS. Omit customLaunchTemplate. Switching to this mode removes the custom launch template association but doesn't
    delete the launch template. When switching"""

    CUSTOM = "CUSTOM"
    MANAGED = "MANAGED"

    __str__ = str.__str__


LaunchTemplateModeUpdateComputeNodeGroupRequestOrStr: TypeAlias = Annotated[
    LaunchTemplateModeUpdateComputeNodeGroupRequest | str,
    open_enum_validator(LaunchTemplateModeUpdateComputeNodeGroupRequest),
]
