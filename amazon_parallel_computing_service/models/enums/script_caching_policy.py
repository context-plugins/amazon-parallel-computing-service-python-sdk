from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScriptCachingPolicy(str, Enum):
    """The caching policy for node lifecycle scripts. The default value is CACHE_ONCE. Valid values: CACHE_ONCE –
    Downloads each script once and reuses it on subsequent boots. REFRESH_ON_REBOOT – Downloads each script on every
    boot."""

    CACHE_ONCE = "CACHE_ONCE"
    REFRESH_ON_REBOOT = "REFRESH_ON_REBOOT"

    __str__ = str.__str__


ScriptCachingPolicyOrStr: TypeAlias = Annotated[ScriptCachingPolicy | str, open_enum_validator(ScriptCachingPolicy)]
