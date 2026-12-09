from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsParallelComputingServiceRegistercomputenodegroupinstanceApi(str, Enum):
    AWS_PARALLEL_COMPUTING_SERVICE_REGISTER_COMPUTE_NODE_GROUP_INSTANCE = "AWSParallelComputingService.RegisterComputeNodeGroupInstance"

    __str__ = str.__str__


XAmzTargetAwsParallelComputingServiceRegistercomputenodegroupinstanceApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsParallelComputingServiceRegistercomputenodegroupinstanceApi | str,
    open_enum_validator(XAmzTargetAwsParallelComputingServiceRegistercomputenodegroupinstanceApi),
]
