from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SlurmCustomSetting(SdkBaseModel):
    parameter_name: str = Field(alias="parameterName")
    """PCS supports custom Slurm settings for clusters, compute node groups, and queues. For more information, see
    Configuring custom Slurm settings in PCS in the PCS User Guide."""

    parameter_value: str = Field(alias="parameterValue")
    """The values for the configured Slurm settings."""


class SlurmCustomSettingDict(TypedDict):
    parameter_name: str
    parameter_value: str
