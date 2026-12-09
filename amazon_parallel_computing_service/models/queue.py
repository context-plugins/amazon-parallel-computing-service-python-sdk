from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .compute_node_group_configuration import ComputeNodeGroupConfiguration, ComputeNodeGroupConfigurationDict
from .enums.status_aws_parallel_computing_service_createqueue_api import (
    StatusAwsParallelComputingServiceCreatequeueApiOrStr,
)
from .error_info import ErrorInfo, ErrorInfoDict
from .queue_slurm_configuration import QueueSlurmConfiguration, QueueSlurmConfigurationDict


class Queue(SdkBaseModel):
    name: str
    """The name that identifies the queue."""

    id: str
    """The generated unique ID of the queue."""

    arn: str
    """The unique Amazon Resource Name (ARN) of the queue."""

    cluster_id: str = Field(alias="clusterId")
    """The ID of the cluster of the queue."""

    created_at: str = Field(alias="createdAt")
    """The date and time the resource was created."""

    modified_at: str = Field(alias="modifiedAt")
    """The date and time the resource was modified."""

    status: StatusAwsParallelComputingServiceCreatequeueApiOrStr
    """The provisioning status of the queue. The provisioning status doesn't indicate the overall health of the queue.
    The resource enters the SUSPENDING and SUSPENDED states when the scheduler is beyond end of life and we have
    suspended the cluster. When in these states, you can't use the cluster. The cluster controller is down and all
    compute instances are terminated. The resources still count toward your service quotas. You can delete a resource if
    its status is SUSPENDED. For more information, see Frequently asked questions about Slurm versions in PCS in the PCS
    User Guide."""

    compute_node_group_configurations: list[ComputeNodeGroupConfiguration] = Field(
        alias="computeNodeGroupConfigurations"
    )
    """The list of compute node group configurations associated with the queue. Queues assign jobs to associated compute
    node groups."""

    slurm_configuration: Optional[QueueSlurmConfiguration] = Field(default=UNSET, alias="slurmConfiguration")
    error_info: Optional[list[ErrorInfo]] = Field(default=UNSET, alias="errorInfo")
    """The list of errors that occurred during queue provisioning."""


class QueueDict(TypedDict):
    name: str
    id: str
    arn: str
    cluster_id: str
    created_at: str
    modified_at: str
    status: StatusAwsParallelComputingServiceCreatequeueApiOrStr
    compute_node_group_configurations: list[ComputeNodeGroupConfigurationDict]
    slurm_configuration: NotRequired[QueueSlurmConfigurationDict]
    error_info: NotRequired[list[ErrorInfoDict]]
