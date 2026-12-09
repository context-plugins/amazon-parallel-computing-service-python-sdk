from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.execution_policy import ExecutionPolicyOrStr
from .enums.on_error import OnErrorOrStr
from .script_source import ScriptSource, ScriptSourceDict


class NodeLifecycleScript(SdkBaseModel):
    name: str
    """A unique name for the script. The name can be up to 64 characters long. Valid characters are letters, numbers,
    spaces, underscores (_), and hyphens (-). The first character must be a letter or a number."""

    script_source: ScriptSource = Field(alias="scriptSource")
    arguments: Optional[list[str]] = UNSET
    """The command-line arguments to pass to the script. You can specify up to 20 arguments, and each argument can be up
    to 256 characters long."""

    on_error: Optional[OnErrorOrStr] = Field(default=UNSET, alias="onError")
    """The behavior when the script fails. The default value is TERMINATE. Valid values: TERMINATE – Terminates the
    compute node. STOP_SEQUENCE – Stops running subsequent scripts in the sequence but doesn't terminate the compute
    node. CONTINUE – Ignores the error and continues running the next script."""

    execution_policy: Optional[ExecutionPolicyOrStr] = Field(default=UNSET, alias="executionPolicy")
    """The policy that determines when the script runs. The default value is FIRST_BOOT_ONLY. Valid values:
    FIRST_BOOT_ONLY – Runs the script only the first time the compute node boots. EVERY_BOOT – Runs the script every
    time the compute node boots, including reboots."""


class NodeLifecycleScriptDict(TypedDict):
    name: str
    script_source: ScriptSourceDict
    arguments: NotRequired[list[str]]
    on_error: NotRequired[OnErrorOrStr]
    execution_policy: NotRequired[ExecutionPolicyOrStr]
