from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetClusterRequest(SdkBaseModel):
    cluster_identifier: str = Field(alias="clusterIdentifier")
    """The name or ID of the cluster."""


class GetClusterRequestDict(TypedDict):
    cluster_identifier: str
