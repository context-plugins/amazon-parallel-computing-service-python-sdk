from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .compute_node_group_slurm_configuration import (
    ComputeNodeGroupSlurmConfiguration,
    ComputeNodeGroupSlurmConfigurationDict,
)
from .custom_launch_template import CustomLaunchTemplate, CustomLaunchTemplateDict
from .enums.launch_template_mode import LaunchTemplateModeOrStr
from .enums.purchase_option import PurchaseOptionOrStr
from .enums.status_aws_parallel_computing_service_createcomputenodegroup_api import (
    StatusAwsParallelComputingServiceCreatecomputenodegroupApiOrStr,
)
from .error_info import ErrorInfo, ErrorInfoDict
from .instance_config import InstanceConfig, InstanceConfigDict
from .node_lifecycle_actions import NodeLifecycleActions, NodeLifecycleActionsDict
from .scaling_configuration import ScalingConfiguration, ScalingConfigurationDict
from .spot_options import SpotOptions, SpotOptionsDict


class ComputeNodeGroup(SdkBaseModel):
    ami_id: Optional[str] = Field(default=UNSET, alias="amiId")
    """The ID of the Amazon Machine Image (AMI) that PCS uses to launch instances. If not present, PCS uses the AMI ID
    specified in the custom launch template."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="securityGroupIds")
    """The IDs of the EC2 security groups configured directly on the compute node group. PCS uses these security groups
    instead of the security groups in the custom launch template. This value isn't present if security groups aren't
    configured directly on the compute node group. In that case, PCS uses the security groups in the custom launch
    template."""

    ssh_key_name: Optional[str] = Field(default=UNSET, alias="sshKeyName")
    """The name of the EC2 key pair configured directly on the compute node group. PCS uses this key pair instead of the
    key pair in the custom launch template. This value isn't present if a key pair isn't configured directly on the
    compute node group. In that case, PCS uses the key pair in the custom launch template, if one is specified."""

    name: str
    """The name that identifies the compute node group."""

    id: str
    """The generated unique ID of the compute node group."""

    arn: str
    """The unique Amazon Resource Name (ARN) of the compute node group."""

    cluster_id: str = Field(alias="clusterId")
    """The ID of the cluster of the compute node group."""

    created_at: str = Field(alias="createdAt")
    """The date and time the resource was created."""

    modified_at: str = Field(alias="modifiedAt")
    """The date and time the resource was modified."""

    status: StatusAwsParallelComputingServiceCreatecomputenodegroupApiOrStr
    """The provisioning status of the compute node group. The provisioning status doesn't indicate the overall health of
    the compute node group. The resource enters the SUSPENDING and SUSPENDED states when the scheduler is beyond end of
    life and we have suspended the cluster. When in these states, you can't use the cluster. The cluster controller is
    down and all compute instances are terminated. The resources still count toward your service quotas. You can delete
    a resource if its status is SUSPENDED. For more information, see Frequently asked questions about Slurm versions in
    PCS in the PCS User Gui"""

    subnet_ids: list[str] = Field(alias="subnetIds")
    """The list of subnet IDs where instances are provisioned by the compute node group. The subnets must be in the same
    VPC as the cluster."""

    purchase_option: Optional[PurchaseOptionOrStr] = Field(default=UNSET, alias="purchaseOption")
    """Specifies how EC2 instances are purchased on your behalf. PCS supports On-Demand Instances, Spot Instances,
    Interruptible Capacity Reservations, On-Demand Capacity Reservations, and Amazon EC2 Capacity Blocks for ML. For
    more information, see Amazon EC2 billing and purchasing options in the Amazon Elastic Compute Cloud User Guide. For
    more information about PCS support for Capacity Blocks, see Using Amazon EC2 Capacity Blocks for ML with PCS in the
    PCS User Guide. For more information about PCS support for interruptible capacity reservations, see Using I-ODCRs
    with PCS in the PCS User Guide. C"""

    launch_template_mode: Optional[LaunchTemplateModeOrStr] = Field(default=UNSET, alias="launchTemplateMode")
    """Indicates whether the compute node group uses a custom launch template or a launch template that PCS manages. The
    default value is CUSTOM. Valid values: CUSTOM – The compute node group uses the launch template in
    customLaunchTemplate. MANAGED – PCS creates and manages the launch template."""

    custom_launch_template: Optional[CustomLaunchTemplate] = Field(default=UNSET, alias="customLaunchTemplate")
    iam_instance_profile_arn: str = Field(alias="iamInstanceProfileArn")
    """The Amazon Resource Name (ARN) of the IAM instance profile used to pass an IAM role when launching EC2 instances.
    The role contained in your instance profile must have the pcs:RegisterComputeNodeGroupInstance permission and the
    role name must start with AWSPCS or must have the path /aws-pcs/. For more information, see IAM instance profiles
    for PCS in the PCS User Guide."""

    scaling_configuration: ScalingConfiguration = Field(alias="scalingConfiguration")
    instance_configs: list[InstanceConfig] = Field(alias="instanceConfigs")
    """A list of EC2 instance configurations that PCS can provision in the compute node group."""

    spot_options: Optional[SpotOptions] = Field(default=UNSET, alias="spotOptions")
    slurm_configuration: Optional[ComputeNodeGroupSlurmConfiguration] = Field(default=UNSET, alias="slurmConfiguration")
    node_lifecycle_actions: Optional[NodeLifecycleActions] = Field(default=UNSET, alias="nodeLifecycleActions")
    error_info: Optional[list[ErrorInfo]] = Field(default=UNSET, alias="errorInfo")
    """The list of errors that occurred during compute node group provisioning."""


class ComputeNodeGroupDict(TypedDict):
    ami_id: NotRequired[str]
    security_group_ids: NotRequired[list[str]]
    ssh_key_name: NotRequired[str]
    name: str
    id: str
    arn: str
    cluster_id: str
    created_at: str
    modified_at: str
    status: StatusAwsParallelComputingServiceCreatecomputenodegroupApiOrStr
    subnet_ids: list[str]
    purchase_option: NotRequired[PurchaseOptionOrStr]
    launch_template_mode: NotRequired[LaunchTemplateModeOrStr]
    custom_launch_template: NotRequired[CustomLaunchTemplateDict]
    iam_instance_profile_arn: str
    scaling_configuration: ScalingConfigurationDict
    instance_configs: list[InstanceConfigDict]
    spot_options: NotRequired[SpotOptionsDict]
    slurm_configuration: NotRequired[ComputeNodeGroupSlurmConfigurationDict]
    node_lifecycle_actions: NotRequired[NodeLifecycleActionsDict]
    error_info: NotRequired[list[ErrorInfoDict]]
