from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OnError(str, Enum):
    """The behavior when the script fails. The default value is TERMINATE. Valid values: TERMINATE – Terminates the
    compute node. STOP_SEQUENCE – Stops running subsequent scripts in the sequence but doesn't terminate the compute
    node. CONTINUE – Ignores the error and continues running the next script."""

    TERMINATE = "TERMINATE"
    STOP_SEQUENCE = "STOP_SEQUENCE"
    CONTINUE = "CONTINUE"

    __str__ = str.__str__


OnErrorOrStr: TypeAlias = Annotated[OnError | str, open_enum_validator(OnError)]
