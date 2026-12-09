from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsParallelComputingServiceListTagsForResourceApi(str, Enum):
    AWS_PARALLEL_COMPUTING_SERVICE_LIST_TAGS_FOR_RESOURCE = "AWSParallelComputingService.ListTagsForResource"

    __str__ = str.__str__


XAmzTargetAwsParallelComputingServiceListTagsForResourceApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsParallelComputingServiceListTagsForResourceApi | str,
    open_enum_validator(XAmzTargetAwsParallelComputingServiceListTagsForResourceApi),
]
