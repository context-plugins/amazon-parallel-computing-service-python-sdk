from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetComputeNodeGroupRequest(SdkBaseModel):
    cluster_identifier: str = Field(alias="clusterIdentifier")
    """The name or ID of the cluster."""

    compute_node_group_identifier: str = Field(alias="computeNodeGroupIdentifier")
    """The name or ID of the compute node group."""


class GetComputeNodeGroupRequestDict(TypedDict):
    cluster_identifier: str
    compute_node_group_identifier: str
