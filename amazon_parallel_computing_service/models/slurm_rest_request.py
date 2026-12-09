from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.mode_variant_xgczmj import ModeVariantXgczmjOrStr


class SlurmRestRequest(SdkBaseModel):
    mode: ModeVariantXgczmjOrStr
    """The default value for mode is NONE. A value of STANDARD means the Slurm REST API is enabled."""


class SlurmRestRequestDict(TypedDict):
    mode: ModeVariantXgczmjOrStr
