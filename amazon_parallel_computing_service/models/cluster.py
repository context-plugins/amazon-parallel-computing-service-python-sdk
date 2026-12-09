from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cluster_slurm_configuration import ClusterSlurmConfiguration, ClusterSlurmConfigurationDict
from .endpoint import Endpoint, EndpointDict
from .enums.size import SizeOrStr
from .enums.status import StatusOrStr
from .error_info import ErrorInfo, ErrorInfoDict
from .networking import Networking, NetworkingDict
from .scheduler import Scheduler, SchedulerDict


class Cluster(SdkBaseModel):
    name: str
    """The name that identifies the cluster."""

    id: str
    """The generated unique ID of the cluster."""

    arn: str
    """The unique Amazon Resource Name (ARN) of the cluster."""

    status: StatusOrStr
    """The provisioning status of the cluster. The provisioning status doesn't indicate the overall health of the
    cluster. The resource enters the SUSPENDING and SUSPENDED states when the scheduler is beyond end of life and we
    have suspended the cluster. When in these states, you can't use the cluster. The cluster controller is down and all
    compute instances are terminated. The resources still count toward your service quotas. You can delete a resource if
    its status is SUSPENDED. For more information, see Frequently asked questions about Slurm versions in PCS in the PCS
    User Guide."""

    created_at: str = Field(alias="createdAt")
    """The date and time the resource was created."""

    modified_at: str = Field(alias="modifiedAt")
    """The date and time the resource was modified."""

    scheduler: Scheduler
    size: SizeOrStr
    """The size of the cluster. SMALL: 32 compute nodes and 256 jobs MEDIUM: 512 compute nodes and 8192 jobs LARGE: 2048
    compute nodes and 16,384 jobs"""

    slurm_configuration: Optional[ClusterSlurmConfiguration] = Field(default=UNSET, alias="slurmConfiguration")
    networking: Networking
    endpoints: Optional[list[Endpoint]] = UNSET
    """The list of endpoints available for interaction with the scheduler."""

    error_info: Optional[list[ErrorInfo]] = Field(default=UNSET, alias="errorInfo")
    """The list of errors that occurred during cluster provisioning."""


class ClusterDict(TypedDict):
    name: str
    id: str
    arn: str
    status: StatusOrStr
    created_at: str
    modified_at: str
    scheduler: SchedulerDict
    size: SizeOrStr
    slurm_configuration: NotRequired[ClusterSlurmConfigurationDict]
    networking: NetworkingDict
    endpoints: NotRequired[list[EndpointDict]]
    error_info: NotRequired[list[ErrorInfoDict]]
