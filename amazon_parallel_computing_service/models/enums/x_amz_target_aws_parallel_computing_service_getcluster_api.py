from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsParallelComputingServiceGetclusterApi(str, Enum):
    AWS_PARALLEL_COMPUTING_SERVICE_GET_CLUSTER = "AWSParallelComputingService.GetCluster"

    __str__ = str.__str__


XAmzTargetAwsParallelComputingServiceGetclusterApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsParallelComputingServiceGetclusterApi | str,
    open_enum_validator(XAmzTargetAwsParallelComputingServiceGetclusterApi),
]
