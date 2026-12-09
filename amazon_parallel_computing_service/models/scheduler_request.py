from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SchedulerRequest(SdkBaseModel):
    type_: Literal["SLURM"] = Field(default="SLURM", alias="type")
    """The software PCS uses to manage cluster scaling and job scheduling."""

    version: str
    """The version of the specified scheduling software that PCS uses to manage cluster scaling and job scheduling. For
    more information, see Slurm versions in PCS in the PCS User Guide. Valid Values: 24.11 | 25.05 | 25.11 | 26.05"""


class SchedulerRequestDict(TypedDict):
    type_: Literal["SLURM"]
    version: str
