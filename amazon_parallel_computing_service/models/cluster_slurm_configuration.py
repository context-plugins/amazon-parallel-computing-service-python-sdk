from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .accounting import Accounting, AccountingDict
from .cgroup_custom_setting import CgroupCustomSetting, CgroupCustomSettingDict
from .jwt_auth import JwtAuth, JwtAuthDict
from .slurm_auth_key import SlurmAuthKey, SlurmAuthKeyDict
from .slurm_custom_setting import SlurmCustomSetting, SlurmCustomSettingDict
from .slurm_rest import SlurmRest, SlurmRestDict
from .slurmdbd_custom_setting import SlurmdbdCustomSetting, SlurmdbdCustomSettingDict


class ClusterSlurmConfiguration(SdkBaseModel):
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

    auth_key: Optional[SlurmAuthKey] = Field(default=UNSET, alias="authKey")
    jwt_auth: Optional[JwtAuth] = Field(default=UNSET, alias="jwtAuth")
    accounting: Optional[Accounting] = UNSET
    slurm_rest: Optional[SlurmRest] = Field(default=UNSET, alias="slurmRest")


class ClusterSlurmConfigurationDict(TypedDict):
    scale_down_idle_time_in_seconds: NotRequired[int]
    slurm_custom_settings: NotRequired[list[SlurmCustomSettingDict]]
    slurmdbd_custom_settings: NotRequired[list[SlurmdbdCustomSettingDict]]
    cgroup_custom_settings: NotRequired[list[CgroupCustomSettingDict]]
    auth_key: NotRequired[SlurmAuthKeyDict]
    jwt_auth: NotRequired[JwtAuthDict]
    accounting: NotRequired[AccountingDict]
    slurm_rest: NotRequired[SlurmRestDict]
