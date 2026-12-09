from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsParallelComputingServiceUpdateclusterApi(str, Enum):
    AWS_PARALLEL_COMPUTING_SERVICE_UPDATE_CLUSTER = "AWSParallelComputingService.UpdateCluster"

    __str__ = str.__str__


XAmzTargetAwsParallelComputingServiceUpdateclusterApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsParallelComputingServiceUpdateclusterApi | str,
    open_enum_validator(XAmzTargetAwsParallelComputingServiceUpdateclusterApi),
]
