from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsParallelComputingServiceGetcomputenodegroupApi(str, Enum):
    AWS_PARALLEL_COMPUTING_SERVICE_GET_COMPUTE_NODE_GROUP = "AWSParallelComputingService.GetComputeNodeGroup"

    __str__ = str.__str__


XAmzTargetAwsParallelComputingServiceGetcomputenodegroupApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsParallelComputingServiceGetcomputenodegroupApi | str,
    open_enum_validator(XAmzTargetAwsParallelComputingServiceGetcomputenodegroupApi),
]
