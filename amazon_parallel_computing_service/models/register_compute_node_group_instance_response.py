from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .endpoint import Endpoint, EndpointDict
from .node_lifecycle_actions import NodeLifecycleActions, NodeLifecycleActionsDict


class RegisterComputeNodeGroupInstanceResponse(SdkBaseModel):
    node_id: str = Field(alias="nodeID")
    """The scheduler node ID for this instance."""

    shared_secret: str = Field(alias="sharedSecret")
    """For the Slurm scheduler, this is the shared Munge key the scheduler uses to authenticate compute node group
    instances."""

    endpoints: list[Endpoint]
    """The list of endpoints available for interaction with the scheduler."""

    cluster_name: Optional[str] = Field(default=UNSET, alias="clusterName")
    """The name of the cluster that the compute node registered into."""

    compute_node_group_id: Optional[str] = Field(default=UNSET, alias="computeNodeGroupId")
    """The ID of the compute node group that the compute node registered into."""

    compute_node_group_name: Optional[str] = Field(default=UNSET, alias="computeNodeGroupName")
    """The name of the compute node group that the compute node registered into."""

    node_lifecycle_actions: Optional[NodeLifecycleActions] = Field(default=UNSET, alias="nodeLifecycleActions")
    scheduler_version: Optional[str] = Field(default=UNSET, alias="schedulerVersion")
    """The scheduler version that the cluster is running. A compute node uses this value to run the matching scheduler
    version."""


class RegisterComputeNodeGroupInstanceResponseDict(TypedDict):
    node_id: str
    shared_secret: str
    endpoints: list[EndpointDict]
    cluster_name: NotRequired[str]
    compute_node_group_id: NotRequired[str]
    compute_node_group_name: NotRequired[str]
    node_lifecycle_actions: NotRequired[NodeLifecycleActionsDict]
    scheduler_version: NotRequired[str]
