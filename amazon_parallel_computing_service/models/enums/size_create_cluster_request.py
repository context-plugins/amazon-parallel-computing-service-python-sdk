from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SizeCreateClusterRequest(str, Enum):
    """A value that determines the maximum number of compute nodes in the cluster and the maximum number of jobs (active
    and queued). SMALL: 32 compute nodes and 256 jobs MEDIUM: 512 compute nodes and 8192 jobs LARGE: 2048 compute nodes
    and 16,384 jobs"""

    SMALL = "SMALL"
    MEDIUM = "MEDIUM"
    LARGE = "LARGE"

    __str__ = str.__str__


SizeCreateClusterRequestOrStr: TypeAlias = Annotated[
    SizeCreateClusterRequest | str, open_enum_validator(SizeCreateClusterRequest)
]
