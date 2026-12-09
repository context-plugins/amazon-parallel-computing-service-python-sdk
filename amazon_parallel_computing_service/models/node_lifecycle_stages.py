from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .node_lifecycle_script import NodeLifecycleScript, NodeLifecycleScriptDict


class NodeLifecycleStages(SdkBaseModel):
    node_bootstrapped: Optional[list[NodeLifecycleScript]] = Field(default=UNSET, alias="nodeBootstrapped")
    """The scripts to run after PCS finishes setting up the compute node and before the Slurm daemon (slurmd) starts.
    Use this stage for tasks that must complete before the node accepts jobs, such as mounting shared storage,
    configuring networking, or installing software packages."""

    node_ready: Optional[list[NodeLifecycleScript]] = Field(default=UNSET, alias="nodeReady")
    """The scripts to run after the Slurm daemon (slurmd) starts and the compute node registers with the Slurm
    controller. Use this stage for tasks that require Slurm to be running, such as running Slurm commands."""


class NodeLifecycleStagesDict(TypedDict):
    node_bootstrapped: NotRequired[list[NodeLifecycleScriptDict]]
    node_ready: NotRequired[list[NodeLifecycleScriptDict]]
