from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .compute_node_group_slurm_configuration_request import (
    ComputeNodeGroupSlurmConfigurationRequest,
    ComputeNodeGroupSlurmConfigurationRequestDict,
)
from .custom_launch_template import CustomLaunchTemplate, CustomLaunchTemplateDict
from .enums.launch_template_mode_create_compute_node_group_request import (
    LaunchTemplateModeCreateComputeNodeGroupRequestOrStr,
)
from .enums.purchase_option import PurchaseOptionOrStr
from .instance_config import InstanceConfig, InstanceConfigDict
from .node_lifecycle_actions_request import NodeLifecycleActionsRequest, NodeLifecycleActionsRequestDict
from .scaling_configuration_request import ScalingConfigurationRequest, ScalingConfigurationRequestDict
from .spot_options import SpotOptions, SpotOptionsDict


class CreateComputeNodeGroupRequest(SdkBaseModel):
    ami_id: Optional[str] = Field(default=UNSET, alias="amiId")
    """The ID of the Amazon Machine Image (AMI) that PCS uses to launch compute nodes (Amazon EC2 instances). This value
    overrides the AMI ID in the custom launch template. If you don't provide this value, PCS uses the AMI ID specified
    in the custom launch template. You must provide this value if launchTemplateMode is MANAGED."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="securityGroupIds")
    """The IDs of the EC2 security groups to configure directly on the compute node group. The security groups must be
    in the same VPC as the cluster. PCS uses these security groups instead of the security groups in the custom launch
    template. You can't specify this value if the custom launch template defines network interfaces. If you don't
    provide this value, PCS uses the security groups in the custom launch template. You must provide this value if
    launchTemplateMode is MANAGED. For more information, see Configuring instance settings for compute node groups in
    PCS in the PCS User Guide."""

    ssh_key_name: Optional[str] = Field(default=UNSET, alias="sshKeyName")
    """The name of the EC2 key pair to configure directly on the compute node group. The key pair must exist in your
    account and Amazon Web Services Region. PCS uses this key pair instead of the key pair in the custom launch
    template. If you don't provide this value, PCS uses the key pair in the custom launch template, if one is specified.
    You must have permission for ec2:DescribeKeyPairs. If you delete the key pair later, future instance launches can
    fail. For more information, see Configuring instance settings for compute node groups in PCS in the PCS User
    Guide."""

    cluster_identifier: str = Field(alias="clusterIdentifier")
    """The name or ID of the cluster to create a compute node group in."""

    compute_node_group_name: str = Field(alias="computeNodeGroupName")
    """A name to identify the cluster. Example: MyCluster"""

    subnet_ids: list[str] = Field(alias="subnetIds")
    """The list of subnet IDs where the compute node group launches instances. Subnets must be in the same VPC as the
    cluster."""

    purchase_option: Optional[PurchaseOptionOrStr] = Field(default=UNSET, alias="purchaseOption")
    """Specifies how EC2 instances are purchased on your behalf. PCS supports On-Demand Instances, Spot Instances,
    Interruptible Capacity Reservations, On-Demand Capacity Reservations, and Amazon EC2 Capacity Blocks for ML. For
    more information, see Amazon EC2 billing and purchasing options in the Amazon Elastic Compute Cloud User Guide. For
    more information about PCS support for Capacity Blocks, see Using Amazon EC2 Capacity Blocks for ML with PCS in the
    PCS User Guide. For more information about PCS support for interruptible capacity reservations, see Using I-ODCRs
    with PCS in the PCS User Guide. C"""

    launch_template_mode: Optional[LaunchTemplateModeCreateComputeNodeGroupRequestOrStr] = Field(
        default=UNSET, alias="launchTemplateMode"
    )
    """Specifies whether the compute node group uses a custom launch template or a launch template that PCS manages. The
    default value is CUSTOM. If the value is CUSTOM, provide customLaunchTemplate. If the value is MANAGED, omit
    customLaunchTemplate and provide amiId and securityGroupIds."""

    custom_launch_template: Optional[CustomLaunchTemplate] = Field(default=UNSET, alias="customLaunchTemplate")
    iam_instance_profile_arn: str = Field(alias="iamInstanceProfileArn")
    """The Amazon Resource Name (ARN) of the IAM instance profile used to pass an IAM role when launching EC2 instances.
    The role contained in your instance profile must have the pcs:RegisterComputeNodeGroupInstance permission and the
    role name must start with AWSPCS or must have the path /aws-pcs/. For more information, see IAM instance profiles
    for PCS in the PCS User Guide."""

    scaling_configuration: ScalingConfigurationRequest = Field(alias="scalingConfiguration")
    instance_configs: list[InstanceConfig] = Field(alias="instanceConfigs")
    """A list of EC2 instance configurations that PCS can provision in the compute node group."""

    spot_options: Optional[SpotOptions] = Field(default=UNSET, alias="spotOptions")
    slurm_configuration: Optional[ComputeNodeGroupSlurmConfigurationRequest] = Field(
        default=UNSET, alias="slurmConfiguration"
    )
    node_lifecycle_actions: Optional[NodeLifecycleActionsRequest] = Field(default=UNSET, alias="nodeLifecycleActions")
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency
    ensures that an API request completes only once. With an idempotent request, if the original request completes
    successfully, the subsequent retries with the same client token return the result from the original successful
    request and they have no additional effect. If you don't specify a client token, the CLI and SDK automatically
    generate one for you."""

    tags: Optional[dict[str, str]] = UNSET
    """1 or more tags added to the resource. Each tag consists of a tag key and tag value. The tag value is optional and
    can be an empty string."""


class CreateComputeNodeGroupRequestDict(TypedDict):
    ami_id: NotRequired[str]
    security_group_ids: NotRequired[list[str]]
    ssh_key_name: NotRequired[str]
    cluster_identifier: str
    compute_node_group_name: str
    subnet_ids: list[str]
    purchase_option: NotRequired[PurchaseOptionOrStr]
    launch_template_mode: NotRequired[LaunchTemplateModeCreateComputeNodeGroupRequestOrStr]
    custom_launch_template: NotRequired[CustomLaunchTemplateDict]
    iam_instance_profile_arn: str
    scaling_configuration: ScalingConfigurationRequestDict
    instance_configs: list[InstanceConfigDict]
    spot_options: NotRequired[SpotOptionsDict]
    slurm_configuration: NotRequired[ComputeNodeGroupSlurmConfigurationRequestDict]
    node_lifecycle_actions: NotRequired[NodeLifecycleActionsRequestDict]
    client_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]
