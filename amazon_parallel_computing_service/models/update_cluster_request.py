from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .update_cluster_slurm_configuration_request import (
    UpdateClusterSlurmConfigurationRequest,
    UpdateClusterSlurmConfigurationRequestDict,
)
from .update_scheduler_request import UpdateSchedulerRequest, UpdateSchedulerRequestDict


class UpdateClusterRequest(SdkBaseModel):
    cluster_identifier: str = Field(alias="clusterIdentifier")
    """The name or ID of the cluster to update."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency
    ensures that an API request completes only once. With an idempotent request, if the original request completes
    successfully, the subsequent retries with the same client token return the result from the original successful
    request and they have no additional effect. If you don't specify a client token, the CLI and SDK automatically
    generate one for you."""

    slurm_configuration: Optional[UpdateClusterSlurmConfigurationRequest] = Field(
        default=UNSET, alias="slurmConfiguration"
    )
    scheduler: Optional[UpdateSchedulerRequest] = UNSET


class UpdateClusterRequestDict(TypedDict):
    cluster_identifier: str
    client_token: NotRequired[str]
    slurm_configuration: NotRequired[UpdateClusterSlurmConfigurationRequestDict]
    scheduler: NotRequired[UpdateSchedulerRequestDict]
