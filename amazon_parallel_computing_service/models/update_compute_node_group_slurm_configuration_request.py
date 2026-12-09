from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .slurm_custom_setting import SlurmCustomSetting, SlurmCustomSettingDict


class UpdateComputeNodeGroupSlurmConfigurationRequest(SdkBaseModel):
    scale_down_idle_time_in_seconds: Optional[int] = Field(default=UNSET, alias="scaleDownIdleTimeInSeconds")
    """The time (in seconds) before an idle node is scaled down. If not specified, the cluster-level setting applies.
    This overrides the cluster-level scaleDownIdleTimeInSeconds setting. A value of -1 removes the override and applies
    the cluster-level setting to this compute node group. Requires Slurm version 25.11 or later."""

    slurm_custom_settings: Optional[list[SlurmCustomSetting]] = Field(default=UNSET, alias="slurmCustomSettings")
    """Additional Slurm-specific configuration that directly maps to Slurm settings."""

    gres_custom_settings: Optional[list[str]] = Field(default=UNSET, alias="gresCustomSettings")
    """The additional Slurm gres.conf records for the compute node group. Each item is a map of gres.conf attribute
    names to values that describes one gres.conf record, such as a GPU topology, MIG, MPS, or custom GRES entry. PCS
    adds the NodeName= prefix and merges these records with the GPU record it derives from the instance type."""


class UpdateComputeNodeGroupSlurmConfigurationRequestDict(TypedDict):
    scale_down_idle_time_in_seconds: NotRequired[int]
    slurm_custom_settings: NotRequired[list[SlurmCustomSettingDict]]
    gres_custom_settings: NotRequired[list[str]]
