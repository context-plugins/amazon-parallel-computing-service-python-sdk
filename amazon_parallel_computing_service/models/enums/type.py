from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type(str, Enum):
    """Indicates the type of endpoint running at the specific IP address."""

    SLURMCTLD = "SLURMCTLD"
    SLURMDBD = "SLURMDBD"
    SLURMRESTD = "SLURMRESTD"

    __str__ = str.__str__


TypeOrStr: TypeAlias = Annotated[Type | str, open_enum_validator(Type)]
