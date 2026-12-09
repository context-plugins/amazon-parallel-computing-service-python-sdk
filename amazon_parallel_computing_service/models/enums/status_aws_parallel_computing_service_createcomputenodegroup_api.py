from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsParallelComputingServiceCreatecomputenodegroupApi(str, Enum):
    """The provisioning status of the compute node group. The provisioning status doesn't indicate the overall health of
    the compute node group. The resource enters the SUSPENDING and SUSPENDED states when the scheduler is beyond end of
    life and we have suspended the cluster. When in these states, you can't use the cluster. The cluster controller is
    down and all compute instances are terminated. The resources still count toward your service quotas. You can delete
    a resource if its status is SUSPENDED. For more information, see Frequently asked questions about Slurm versions in
    PCS in the PCS User Gui"""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    CREATE_FAILED = "CREATE_FAILED"
    DELETE_FAILED = "DELETE_FAILED"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETED = "DELETED"
    SUSPENDING = "SUSPENDING"
    SUSPENDED = "SUSPENDED"
    RESUMING = "RESUMING"

    __str__ = str.__str__


StatusAwsParallelComputingServiceCreatecomputenodegroupApiOrStr: TypeAlias = Annotated[
    StatusAwsParallelComputingServiceCreatecomputenodegroupApi | str,
    open_enum_validator(StatusAwsParallelComputingServiceCreatecomputenodegroupApi),
]
