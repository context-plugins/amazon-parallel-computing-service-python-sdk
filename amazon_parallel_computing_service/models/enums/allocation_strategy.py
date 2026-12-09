from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AllocationStrategy(str, Enum):
    """The Amazon EC2 allocation strategy PCS uses to provision EC2 instances. PCS supports lowest price, capacity
    optimized, and price capacity optimized. For more information, see Use allocation strategies to determine how EC2
    Fleet or Spot Fleet fulfills Spot and On-Demand capacity in the Amazon Elastic Compute Cloud User Guide. If you
    don't provide this option, it defaults to price capacity optimized."""

    LOWEST_PRICE = "lowest-price"
    CAPACITY_OPTIMIZED = "capacity-optimized"
    PRICE_CAPACITY_OPTIMIZED = "price-capacity-optimized"

    __str__ = str.__str__


AllocationStrategyOrStr: TypeAlias = Annotated[AllocationStrategy | str, open_enum_validator(AllocationStrategy)]
