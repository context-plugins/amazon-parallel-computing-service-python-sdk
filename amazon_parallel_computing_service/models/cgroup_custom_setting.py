from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CgroupCustomSetting(SdkBaseModel):
    parameter_name: str = Field(alias="parameterName")
    """PCS supports custom Cgroup settings for clusters. For more information, see Configuring custom Cgroup settings in
    PCS in the PCS User Guide."""

    parameter_value: str = Field(alias="parameterValue")
    """The values for the configured Cgroup settings."""


class CgroupCustomSettingDict(TypedDict):
    parameter_name: str
    parameter_value: str
