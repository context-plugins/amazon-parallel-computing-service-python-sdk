from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExecutionPolicy(str, Enum):
    """The policy that determines when the script runs. The default value is FIRST_BOOT_ONLY. Valid values:
    FIRST_BOOT_ONLY – Runs the script only the first time the compute node boots. EVERY_BOOT – Runs the script every
    time the compute node boots, including reboots."""

    FIRST_BOOT_ONLY = "FIRST_BOOT_ONLY"
    EVERY_BOOT = "EVERY_BOOT"

    __str__ = str.__str__


ExecutionPolicyOrStr: TypeAlias = Annotated[ExecutionPolicy | str, open_enum_validator(ExecutionPolicy)]
