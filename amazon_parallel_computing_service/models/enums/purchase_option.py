from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PurchaseOption(str, Enum):
    """Specifies how EC2 instances are purchased on your behalf. PCS supports On-Demand Instances, Spot Instances,
    Interruptible Capacity Reservations, On-Demand Capacity Reservations, and Amazon EC2 Capacity Blocks for ML. For
    more information, see Amazon EC2 billing and purchasing options in the Amazon Elastic Compute Cloud User Guide. For
    more information about PCS support for Capacity Blocks, see Using Amazon EC2 Capacity Blocks for ML with PCS in the
    PCS User Guide. For more information about PCS support for interruptible capacity reservations, see Using I-ODCRs
    with PCS in the PCS User Guide. C"""

    ONDEMAND = "ONDEMAND"
    SPOT = "SPOT"
    CAPACITY_BLOCK = "CAPACITY_BLOCK"
    INTERRUPTIBLE_CAPACITY_RESERVATION = "INTERRUPTIBLE_CAPACITY_RESERVATION"

    __str__ = str.__str__


PurchaseOptionOrStr: TypeAlias = Annotated[PurchaseOption | str, open_enum_validator(PurchaseOption)]
