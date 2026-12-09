from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cgroup_custom_setting import CgroupCustomSetting, CgroupCustomSettingDict
from .slurm_custom_setting import SlurmCustomSetting, SlurmCustomSettingDict
from .slurmdbd_custom_setting import SlurmdbdCustomSetting, SlurmdbdCustomSettingDict
from .update_accounting_request import UpdateAccountingRequest, UpdateAccountingRequestDict
from .update_slurm_rest_request import UpdateSlurmRestRequest, UpdateSlurmRestRequestDict


class UpdateClusterSlurmConfigurationRequest(SdkBaseModel):
    scale_down_idle_time_in_seconds: Optional[int] = Field(default=UNSET, alias="scaleDownIdleTimeInSeconds")
    """The time (in seconds) before an idle node is scaled down. Default: 600"""

    slurm_custom_settings: Optional[list[SlurmCustomSetting]] = Field(default=UNSET, alias="slurmCustomSettings")
    """Additional Slurm-specific configuration that directly maps to Slurm settings."""

    slurmdbd_custom_settings: Optional[list[SlurmdbdCustomSetting]] = Field(
        default=UNSET, alias="slurmdbdCustomSettings"
    )
    """Additional SlurmDBD-specific configuration that directly maps to SlurmDBD settings."""

    cgroup_custom_settings: Optional[list[CgroupCustomSetting]] = Field(default=UNSET, alias="cgroupCustomSettings")
    """Additional Cgroup-specific configuration that directly maps to Cgroup settings."""

    accounting: Optional[UpdateAccountingRequest] = UNSET
    slurm_rest: Optional[UpdateSlurmRestRequest] = Field(default=UNSET, alias="slurmRest")


class UpdateClusterSlurmConfigurationRequestDict(TypedDict):
    scale_down_idle_time_in_seconds: NotRequired[int]
    slurm_custom_settings: NotRequired[list[SlurmCustomSettingDict]]
    slurmdbd_custom_settings: NotRequired[list[SlurmdbdCustomSettingDict]]
    cgroup_custom_settings: NotRequired[list[CgroupCustomSettingDict]]
    accounting: NotRequired[UpdateAccountingRequestDict]
    slurm_rest: NotRequired[UpdateSlurmRestRequestDict]
