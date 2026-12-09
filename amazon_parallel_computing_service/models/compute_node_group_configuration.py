from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ComputeNodeGroupConfiguration(SdkBaseModel):
    compute_node_group_id: Optional[str] = Field(default=UNSET, alias="computeNodeGroupId")
    """The compute node group ID for the compute node group configuration."""


class ComputeNodeGroupConfigurationDict(TypedDict):
    compute_node_group_id: NotRequired[str]
