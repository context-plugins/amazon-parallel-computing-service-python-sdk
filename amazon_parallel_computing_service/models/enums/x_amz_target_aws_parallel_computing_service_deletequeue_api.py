from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsParallelComputingServiceDeletequeueApi(str, Enum):
    AWS_PARALLEL_COMPUTING_SERVICE_DELETE_QUEUE = "AWSParallelComputingService.DeleteQueue"

    __str__ = str.__str__


XAmzTargetAwsParallelComputingServiceDeletequeueApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsParallelComputingServiceDeletequeueApi | str,
    open_enum_validator(XAmzTargetAwsParallelComputingServiceDeletequeueApi),
]
