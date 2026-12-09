from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NetworkType(str, Enum):
    """The IP address version the cluster uses. The default is IPV4."""

    IPV4 = "IPV4"
    IPV6 = "IPV6"

    __str__ = str.__str__


NetworkTypeOrStr: TypeAlias = Annotated[NetworkType | str, open_enum_validator(NetworkType)]
