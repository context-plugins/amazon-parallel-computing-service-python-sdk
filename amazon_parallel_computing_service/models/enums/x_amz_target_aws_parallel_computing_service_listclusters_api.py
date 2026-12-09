from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsParallelComputingServiceListclustersApi(str, Enum):
    AWS_PARALLEL_COMPUTING_SERVICE_LIST_CLUSTERS = "AWSParallelComputingService.ListClusters"

    __str__ = str.__str__


XAmzTargetAwsParallelComputingServiceListclustersApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsParallelComputingServiceListclustersApi | str,
    open_enum_validator(XAmzTargetAwsParallelComputingServiceListclustersApi),
]
