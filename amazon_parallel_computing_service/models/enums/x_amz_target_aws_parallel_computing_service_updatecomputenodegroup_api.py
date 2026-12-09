from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsParallelComputingServiceUpdatecomputenodegroupApi(str, Enum):
    AWS_PARALLEL_COMPUTING_SERVICE_UPDATE_COMPUTE_NODE_GROUP = "AWSParallelComputingService.UpdateComputeNodeGroup"

    __str__ = str.__str__


XAmzTargetAwsParallelComputingServiceUpdatecomputenodegroupApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsParallelComputingServiceUpdatecomputenodegroupApi | str,
    open_enum_validator(XAmzTargetAwsParallelComputingServiceUpdatecomputenodegroupApi),
]
