from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateSchedulerRequest(SdkBaseModel):
    version: str
    """The scheduler version to update the cluster to. You can only update to a newer version. For more information
    about supported versions and update paths, see Updating the scheduler version on a cluster in the PCS User Guide.
    Valid Values: 24.05 | 24.11 | 25.05 | 25.11 | 26.05"""


class UpdateSchedulerRequestDict(TypedDict):
    version: str
