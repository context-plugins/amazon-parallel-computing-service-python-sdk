from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsParallelComputingServiceDeleteclusterApi(str, Enum):
    AWS_PARALLEL_COMPUTING_SERVICE_DELETE_CLUSTER = "AWSParallelComputingService.DeleteCluster"

    __str__ = str.__str__


XAmzTargetAwsParallelComputingServiceDeleteclusterApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsParallelComputingServiceDeleteclusterApi | str,
    open_enum_validator(XAmzTargetAwsParallelComputingServiceDeleteclusterApi),
]
