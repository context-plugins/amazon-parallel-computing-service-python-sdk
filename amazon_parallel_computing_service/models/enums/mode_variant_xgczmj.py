from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModeVariantXgczmj(str, Enum):
    """The default value for mode is NONE. A value of STANDARD means the Slurm REST API is enabled."""

    STANDARD = "STANDARD"
    NONE = "NONE"

    __str__ = str.__str__


ModeVariantXgczmjOrStr: TypeAlias = Annotated[ModeVariantXgczmj | str, open_enum_validator(ModeVariantXgczmj)]
