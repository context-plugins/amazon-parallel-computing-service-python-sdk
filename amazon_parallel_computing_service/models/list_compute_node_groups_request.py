from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListComputeNodeGroupsRequest(SdkBaseModel):
    cluster_identifier: str = Field(alias="clusterIdentifier")
    """The name or ID of the cluster to list compute node groups for."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The value of nextToken is a unique pagination token for each page of results returned. If nextToken is returned,
    there are more results available. Make the call again using the returned token to retrieve the next page. Keep all
    other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token returns
    an HTTP 400 InvalidToken error."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results that are returned per call. You can use nextToken to obtain further pages of
    results. The default is 10 results, and the maximum allowed page size is 100 results. A value of 0 uses the
    default."""


class ListComputeNodeGroupsRequestDict(TypedDict):
    cluster_identifier: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
