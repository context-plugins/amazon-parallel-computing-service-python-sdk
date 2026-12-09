from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsParallelComputingServiceCreatequeueApi(str, Enum):
    AWS_PARALLEL_COMPUTING_SERVICE_CREATE_QUEUE = "AWSParallelComputingService.CreateQueue"

    __str__ = str.__str__


XAmzTargetAwsParallelComputingServiceCreatequeueApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsParallelComputingServiceCreatequeueApi | str,
    open_enum_validator(XAmzTargetAwsParallelComputingServiceCreatequeueApi),
]
