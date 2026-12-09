from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetQueueRequest(SdkBaseModel):
    cluster_identifier: str = Field(alias="clusterIdentifier")
    """The name or ID of the cluster of the queue."""

    queue_identifier: str = Field(alias="queueIdentifier")
    """The name or ID of the queue."""


class GetQueueRequestDict(TypedDict):
    cluster_identifier: str
    queue_identifier: str
