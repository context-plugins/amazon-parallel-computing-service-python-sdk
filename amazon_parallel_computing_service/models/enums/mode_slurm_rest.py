from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModeSlurmRest(str, Enum):
    """The default value for mode is NONE. A value of STANDARD means the Slurm REST API is enabled."""

    STANDARD = "STANDARD"
    NONE = "NONE"

    __str__ = str.__str__


ModeSlurmRestOrStr: TypeAlias = Annotated[ModeSlurmRest | str, open_enum_validator(ModeSlurmRest)]
