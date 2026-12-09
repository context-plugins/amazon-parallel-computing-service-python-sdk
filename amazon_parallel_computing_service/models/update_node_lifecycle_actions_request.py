from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.script_caching_policy import ScriptCachingPolicyOrStr
from .node_lifecycle_stages import NodeLifecycleStages, NodeLifecycleStagesDict


class UpdateNodeLifecycleActionsRequest(SdkBaseModel):
    stages: NodeLifecycleStages
    script_caching_policy: Optional[ScriptCachingPolicyOrStr] = Field(default=UNSET, alias="scriptCachingPolicy")
    """The caching policy for node lifecycle scripts. The default value is CACHE_ONCE. Valid values: CACHE_ONCE –
    Downloads each script once and reuses it on subsequent boots. REFRESH_ON_REBOOT – Downloads each script on every
    boot."""


class UpdateNodeLifecycleActionsRequestDict(TypedDict):
    stages: NodeLifecycleStagesDict
    script_caching_policy: NotRequired[ScriptCachingPolicyOrStr]
