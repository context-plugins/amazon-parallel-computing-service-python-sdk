from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsParallelComputingServiceListcomputenodegroupsApi(str, Enum):
    AWS_PARALLEL_COMPUTING_SERVICE_LIST_COMPUTE_NODE_GROUPS = "AWSParallelComputingService.ListComputeNodeGroups"

    __str__ = str.__str__


XAmzTargetAwsParallelComputingServiceListcomputenodegroupsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsParallelComputingServiceListcomputenodegroupsApi | str,
    open_enum_validator(XAmzTargetAwsParallelComputingServiceListcomputenodegroupsApi),
]
