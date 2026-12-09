from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SlurmdbdCustomSetting(SdkBaseModel):
    parameter_name: str = Field(alias="parameterName")
    """PCS supports custom SlurmDBD settings for clusters. For more information, see Configuring custom SlurmDBD
    settings in PCS in the PCS User Guide."""

    parameter_value: str = Field(alias="parameterValue")
    """The values for the configured SlurmDBD settings."""


class SlurmdbdCustomSettingDict(TypedDict):
    parameter_name: str
    parameter_value: str
