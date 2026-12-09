from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.mode_slurm_rest import ModeSlurmRestOrStr


class SlurmRestAwsParallelComputingServiceGetclusterApi(SdkBaseModel):
    mode: ModeSlurmRestOrStr
    """The default value for mode is NONE. A value of STANDARD means the Slurm REST API is enabled."""


class SlurmRestAwsParallelComputingServiceGetclusterApiDict(TypedDict):
    mode: ModeSlurmRestOrStr
