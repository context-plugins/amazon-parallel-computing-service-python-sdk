from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.mode import ModeOrStr


class UpdateAccountingRequest(SdkBaseModel):
    default_purge_time_in_days: Optional[int] = Field(default=UNSET, alias="defaultPurgeTimeInDays")
    """The default value for all purge settings for slurmdbd.conf. For more information, see the slurmdbd.conf
    documentation at SchedMD. The default value for defaultPurgeTimeInDays is -1. A value of -1 means there is no purge
    time and records persist as long as the cluster exists. 0 isn't a valid value."""

    mode: Optional[ModeOrStr] = UNSET
    """The default value for mode is NONE. A value of STANDARD means Slurm accounting is enabled."""


class UpdateAccountingRequestDict(TypedDict):
    default_purge_time_in_days: NotRequired[int]
    mode: NotRequired[ModeOrStr]
