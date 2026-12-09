from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsParallelComputingServiceUpdatequeueApi(str, Enum):
    AWS_PARALLEL_COMPUTING_SERVICE_UPDATE_QUEUE = "AWSParallelComputingService.UpdateQueue"

    __str__ = str.__str__


XAmzTargetAwsParallelComputingServiceUpdatequeueApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsParallelComputingServiceUpdatequeueApi | str,
    open_enum_validator(XAmzTargetAwsParallelComputingServiceUpdatequeueApi),
]
