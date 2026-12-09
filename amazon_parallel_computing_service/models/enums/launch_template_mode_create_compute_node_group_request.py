from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LaunchTemplateModeCreateComputeNodeGroupRequest(str, Enum):
    """Specifies whether the compute node group uses a custom launch template or a launch template that PCS manages. The
    default value is CUSTOM. If the value is CUSTOM, provide customLaunchTemplate. If the value is MANAGED, omit
    customLaunchTemplate and provide amiId and securityGroupIds."""

    CUSTOM = "CUSTOM"
    MANAGED = "MANAGED"

    __str__ = str.__str__


LaunchTemplateModeCreateComputeNodeGroupRequestOrStr: TypeAlias = Annotated[
    LaunchTemplateModeCreateComputeNodeGroupRequest | str,
    open_enum_validator(LaunchTemplateModeCreateComputeNodeGroupRequest),
]
