from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.mode_variant_xgczmj import ModeVariantXgczmjOrStr


class UpdateSlurmRestRequest(SdkBaseModel):
    mode: Optional[ModeVariantXgczmjOrStr] = UNSET
    """The default value for mode is NONE. A value of STANDARD means the Slurm REST API is enabled."""


class UpdateSlurmRestRequestDict(TypedDict):
    mode: NotRequired[ModeVariantXgczmjOrStr]
