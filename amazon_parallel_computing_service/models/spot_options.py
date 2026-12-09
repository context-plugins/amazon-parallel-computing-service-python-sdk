from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.allocation_strategy import AllocationStrategyOrStr


class SpotOptions(SdkBaseModel):
    allocation_strategy: Optional[AllocationStrategyOrStr] = Field(default=UNSET, alias="allocationStrategy")
    """The Amazon EC2 allocation strategy PCS uses to provision EC2 instances. PCS supports lowest price, capacity
    optimized, and price capacity optimized. For more information, see Use allocation strategies to determine how EC2
    Fleet or Spot Fleet fulfills Spot and On-Demand capacity in the Amazon Elastic Compute Cloud User Guide. If you
    don't provide this option, it defaults to price capacity optimized."""


class SpotOptionsDict(TypedDict):
    allocation_strategy: NotRequired[AllocationStrategyOrStr]
