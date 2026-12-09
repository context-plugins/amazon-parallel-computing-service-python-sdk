from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cluster_slurm_configuration_request import ClusterSlurmConfigurationRequest, ClusterSlurmConfigurationRequestDict
from .enums.size_create_cluster_request import SizeCreateClusterRequestOrStr
from .networking_request import NetworkingRequest, NetworkingRequestDict
from .scheduler_request import SchedulerRequest, SchedulerRequestDict


class CreateClusterRequest(SdkBaseModel):
    cluster_name: str = Field(alias="clusterName")
    """A name to identify the cluster. Example: MyCluster"""

    scheduler: SchedulerRequest
    size: SizeCreateClusterRequestOrStr
    """A value that determines the maximum number of compute nodes in the cluster and the maximum number of jobs (active
    and queued). SMALL: 32 compute nodes and 256 jobs MEDIUM: 512 compute nodes and 8192 jobs LARGE: 2048 compute nodes
    and 16,384 jobs"""

    networking: NetworkingRequest
    slurm_configuration: Optional[ClusterSlurmConfigurationRequest] = Field(default=UNSET, alias="slurmConfiguration")
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency
    ensures that an API request completes only once. With an idempotent request, if the original request completes
    successfully, the subsequent retries with the same client token return the result from the original successful
    request and they have no additional effect. If you don't specify a client token, the CLI and SDK automatically
    generate one for you."""

    tags: Optional[dict[str, str]] = UNSET
    """1 or more tags added to the resource. Each tag consists of a tag key and tag value. The tag value is optional and
    can be an empty string."""


class CreateClusterRequestDict(TypedDict):
    cluster_name: str
    scheduler: SchedulerRequestDict
    size: SizeCreateClusterRequestOrStr
    networking: NetworkingRequestDict
    slurm_configuration: NotRequired[ClusterSlurmConfigurationRequestDict]
    client_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]
