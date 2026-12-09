from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsParallelComputingServiceTagResourceApi(str, Enum):
    AWS_PARALLEL_COMPUTING_SERVICE_TAG_RESOURCE = "AWSParallelComputingService.TagResource"

    __str__ = str.__str__


XAmzTargetAwsParallelComputingServiceTagResourceApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsParallelComputingServiceTagResourceApi | str,
    open_enum_validator(XAmzTargetAwsParallelComputingServiceTagResourceApi),
]
