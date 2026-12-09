from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsParallelComputingServiceDeletecomputenodegroupApi(str, Enum):
    AWS_PARALLEL_COMPUTING_SERVICE_DELETE_COMPUTE_NODE_GROUP = "AWSParallelComputingService.DeleteComputeNodeGroup"

    __str__ = str.__str__


XAmzTargetAwsParallelComputingServiceDeletecomputenodegroupApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsParallelComputingServiceDeletecomputenodegroupApi | str,
    open_enum_validator(XAmzTargetAwsParallelComputingServiceDeletecomputenodegroupApi),
]
