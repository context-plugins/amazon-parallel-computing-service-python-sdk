from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteClusterRequest(SdkBaseModel):
    cluster_identifier: str = Field(alias="clusterIdentifier")
    """The name or ID of the cluster to delete."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency
    ensures that an API request completes only once. With an idempotent request, if the original request completes
    successfully, the subsequent retries with the same client token return the result from the original successful
    request and they have no additional effect. If you don't specify a client token, the CLI and SDK automatically
    generate one for you."""


class DeleteClusterRequestDict(TypedDict):
    cluster_identifier: str
    client_token: NotRequired[str]
