from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsParallelComputingServiceUntagResourceApi(str, Enum):
    AWS_PARALLEL_COMPUTING_SERVICE_UNTAG_RESOURCE = "AWSParallelComputingService.UntagResource"

    __str__ = str.__str__


XAmzTargetAwsParallelComputingServiceUntagResourceApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsParallelComputingServiceUntagResourceApi | str,
    open_enum_validator(XAmzTargetAwsParallelComputingServiceUntagResourceApi),
]
