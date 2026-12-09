from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .compute_node_group import ComputeNodeGroup, ComputeNodeGroupDict


class GetComputeNodeGroupResponse(SdkBaseModel):
    compute_node_group: Optional[ComputeNodeGroup] = Field(default=UNSET, alias="computeNodeGroup")


class GetComputeNodeGroupResponseDict(TypedDict):
    compute_node_group: NotRequired[ComputeNodeGroupDict]
