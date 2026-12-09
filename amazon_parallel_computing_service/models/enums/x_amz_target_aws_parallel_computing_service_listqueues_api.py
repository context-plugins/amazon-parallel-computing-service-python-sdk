from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsParallelComputingServiceListqueuesApi(str, Enum):
    AWS_PARALLEL_COMPUTING_SERVICE_LIST_QUEUES = "AWSParallelComputingService.ListQueues"

    __str__ = str.__str__


XAmzTargetAwsParallelComputingServiceListqueuesApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsParallelComputingServiceListqueuesApi | str,
    open_enum_validator(XAmzTargetAwsParallelComputingServiceListqueuesApi),
]
