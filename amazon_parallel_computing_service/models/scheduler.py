from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Scheduler(SdkBaseModel):
    type_: Literal["SLURM"] = Field(default="SLURM", alias="type")
    """The software PCS uses to manage cluster scaling and job scheduling."""

    version: str
    """The version of the specified scheduling software that PCS uses to manage cluster scaling and job scheduling. You
    can update this version using the UpdateCluster API action. For more information, see Updating the scheduler version
    on a cluster and Slurm versions in PCS in the PCS User Guide. Valid Values: 23.11 | 24.05 | 24.11 | 25.05 | 25.11 |
    26.05"""


class SchedulerDict(TypedDict):
    type_: Literal["SLURM"]
    version: str
