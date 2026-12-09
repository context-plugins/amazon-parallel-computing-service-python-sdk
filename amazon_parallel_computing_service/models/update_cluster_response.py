from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cluster import Cluster, ClusterDict


class UpdateClusterResponse(SdkBaseModel):
    cluster: Optional[Cluster] = UNSET


class UpdateClusterResponseDict(TypedDict):
    cluster: NotRequired[ClusterDict]
