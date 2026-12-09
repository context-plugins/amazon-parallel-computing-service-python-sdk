from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cluster_summary import ClusterSummary, ClusterSummaryDict


class ListClustersResponse(SdkBaseModel):
    clusters: list[ClusterSummary]
    """The list of clusters."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The value of nextToken is a unique pagination token for each page of results returned. If nextToken is returned,
    there are more results available. Make the call again using the returned token to retrieve the next page. Keep all
    other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token returns
    an HTTP 400 InvalidToken error."""


class ListClustersResponseDict(TypedDict):
    clusters: list[ClusterSummaryDict]
    next_token: NotRequired[str]
