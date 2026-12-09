from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RegisterComputeNodeGroupInstanceRequest(SdkBaseModel):
    cluster_identifier: str = Field(alias="clusterIdentifier")
    """The name or ID of the cluster to register the compute node group instance in."""

    bootstrap_id: str = Field(alias="bootstrapId")
    """The client-generated token to allow for retries."""


class RegisterComputeNodeGroupInstanceRequestDict(TypedDict):
    cluster_identifier: str
    bootstrap_id: str
