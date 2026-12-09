from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status import StatusOrStr


class ClusterSummary(SdkBaseModel):
    name: str
    """The name that identifies the cluster."""

    id: str
    """The generated unique ID of the cluster."""

    arn: str
    """The unique Amazon Resource Name (ARN) of the cluster."""

    created_at: str = Field(alias="createdAt")
    """The date and time the resource was created."""

    modified_at: str = Field(alias="modifiedAt")
    """The date and time the resource was modified."""

    status: StatusOrStr
    """The provisioning status of the cluster. The provisioning status doesn't indicate the overall health of the
    cluster. The resource enters the SUSPENDING and SUSPENDED states when the scheduler is beyond end of life and we
    have suspended the cluster. When in these states, you can't use the cluster. The cluster controller is down and all
    compute instances are terminated. The resources still count toward your service quotas. You can delete a resource if
    its status is SUSPENDED. For more information, see Frequently asked questions about Slurm versions in PCS in the PCS
    User Guide."""


class ClusterSummaryDict(TypedDict):
    name: str
    id: str
    arn: str
    created_at: str
    modified_at: str
    status: StatusOrStr
