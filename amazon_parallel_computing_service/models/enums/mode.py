from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Mode(str, Enum):
    """The default value for mode is NONE. A value of STANDARD means Slurm accounting is enabled."""

    STANDARD = "STANDARD"
    NONE = "NONE"

    __str__ = str.__str__


ModeOrStr: TypeAlias = Annotated[Mode | str, open_enum_validator(Mode)]
