from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsParallelComputingServiceCreatecomputenodegroupApi(str, Enum):
    AWS_PARALLEL_COMPUTING_SERVICE_CREATE_COMPUTE_NODE_GROUP = "AWSParallelComputingService.CreateComputeNodeGroup"

    __str__ = str.__str__


XAmzTargetAwsParallelComputingServiceCreatecomputenodegroupApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsParallelComputingServiceCreatecomputenodegroupApi | str,
    open_enum_validator(XAmzTargetAwsParallelComputingServiceCreatecomputenodegroupApi),
]
