from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .slurm_custom_setting import SlurmCustomSetting, SlurmCustomSettingDict


class UpdateQueueSlurmConfigurationRequest(SdkBaseModel):
    slurm_custom_settings: Optional[list[SlurmCustomSetting]] = Field(default=UNSET, alias="slurmCustomSettings")
    """Additional Slurm-specific configuration that directly maps to Slurm settings."""


class UpdateQueueSlurmConfigurationRequestDict(TypedDict):
    slurm_custom_settings: NotRequired[list[SlurmCustomSettingDict]]
