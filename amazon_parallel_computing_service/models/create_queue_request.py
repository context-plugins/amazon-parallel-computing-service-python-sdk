from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .compute_node_group_configuration import ComputeNodeGroupConfiguration, ComputeNodeGroupConfigurationDict
from .queue_slurm_configuration_request import QueueSlurmConfigurationRequest, QueueSlurmConfigurationRequestDict


class CreateQueueRequest(SdkBaseModel):
    cluster_identifier: str = Field(alias="clusterIdentifier")
    """The name or ID of the cluster for which to create a queue."""

    queue_name: str = Field(alias="queueName")
    """A name to identify the queue."""

    compute_node_group_configurations: Optional[list[ComputeNodeGroupConfiguration]] = Field(
        default=UNSET, alias="computeNodeGroupConfigurations"
    )
    """The list of compute node group configurations to associate with the queue. Queues assign jobs to associated
    compute node groups."""

    slurm_configuration: Optional[QueueSlurmConfigurationRequest] = Field(default=UNSET, alias="slurmConfiguration")
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency
    ensures that an API request completes only once. With an idempotent request, if the original request completes
    successfully, the subsequent retries with the same client token return the result from the original successful
    request and they have no additional effect. If you don't specify a client token, the CLI and SDK automatically
    generate one for you."""

    tags: Optional[dict[str, str]] = UNSET
    """1 or more tags added to the resource. Each tag consists of a tag key and tag value. The tag value is optional and
    can be an empty string."""


class CreateQueueRequestDict(TypedDict):
    cluster_identifier: str
    queue_name: str
    compute_node_group_configurations: NotRequired[list[ComputeNodeGroupConfigurationDict]]
    slurm_configuration: NotRequired[QueueSlurmConfigurationRequestDict]
    client_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]
