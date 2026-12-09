from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ScalingConfigurationRequest(SdkBaseModel):
    min_instance_count: int = Field(alias="minInstanceCount")
    """The lower bound of the number of instances allowed in the compute fleet."""

    max_instance_count: int = Field(alias="maxInstanceCount")
    """The upper bound of the number of instances allowed in the compute fleet."""


class ScalingConfigurationRequestDict(TypedDict):
    min_instance_count: int
    max_instance_count: int
