from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsParallelComputingServiceGetqueueApi(str, Enum):
    AWS_PARALLEL_COMPUTING_SERVICE_GET_QUEUE = "AWSParallelComputingService.GetQueue"

    __str__ = str.__str__


XAmzTargetAwsParallelComputingServiceGetqueueApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsParallelComputingServiceGetqueueApi | str,
    open_enum_validator(XAmzTargetAwsParallelComputingServiceGetqueueApi),
]
