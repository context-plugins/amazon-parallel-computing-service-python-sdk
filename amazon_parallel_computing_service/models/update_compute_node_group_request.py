from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_launch_template import CustomLaunchTemplate, CustomLaunchTemplateDict
from .enums.launch_template_mode_update_compute_node_group_request import (
    LaunchTemplateModeUpdateComputeNodeGroupRequestOrStr,
)
from .enums.purchase_option import PurchaseOptionOrStr
from .scaling_configuration_request import ScalingConfigurationRequest, ScalingConfigurationRequestDict
from .spot_options import SpotOptions, SpotOptionsDict
from .update_compute_node_group_slurm_configuration_request import (
    UpdateComputeNodeGroupSlurmConfigurationRequest,
    UpdateComputeNodeGroupSlurmConfigurationRequestDict,
)
from .update_node_lifecycle_actions_request import (
    UpdateNodeLifecycleActionsRequest,
    UpdateNodeLifecycleActionsRequestDict,
)


class UpdateComputeNodeGroupRequest(SdkBaseModel):
    ami_id: Optional[str] = Field(default=UNSET, alias="amiId")
    """The ID of the Amazon Machine Image (AMI) that PCS uses to launch instances. This value overrides the AMI ID in
    the custom launch template. Specify an empty string ("") to remove the AMI ID from the compute node group and use
    the AMI ID specified in the custom launch template. Omit this value to leave the current setting unchanged."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="securityGroupIds")
    """The IDs of the EC2 security groups to configure directly on the compute node group. The security groups must be
    in the same VPC as the cluster. PCS uses these security groups instead of the security groups in the custom launch
    template. You can't specify this value if the custom launch template defines network interfaces. Specify an empty
    list ([]) to remove the security groups from the compute node group and use the security groups in the custom launch
    template. Omit this value to leave the current setting unchanged."""

    ssh_key_name: Optional[str] = Field(default=UNSET, alias="sshKeyName")
    """The name of the EC2 key pair to configure directly on the compute node group. The key pair must exist in your
    account and Amazon Web Services Region. PCS uses this key pair instead of the key pair in the custom launch
    template. Specify an empty string ("") to remove the key pair from the compute node group and use the key pair in
    the custom launch template. Omit this value to leave the current setting unchanged. You must have permission for
    ec2:DescribeKeyPairs to specify a key pair. If you delete the key pair later, future instance launches can fail."""

    cluster_identifier: str = Field(alias="clusterIdentifier")
    """The name or ID of the cluster of the compute node group."""

    compute_node_group_identifier: str = Field(alias="computeNodeGroupIdentifier")
    """The name or ID of the compute node group."""

    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="subnetIds")
    """The list of subnet IDs where the compute node group provisions instances. The subnets must be in the same VPC as
    the cluster."""

    launch_template_mode: Optional[LaunchTemplateModeUpdateComputeNodeGroupRequestOrStr] = Field(
        default=UNSET, alias="launchTemplateMode"
    )
    """Specifies whether the compute node group uses a custom launch template or a launch template that PCS manages.
    Omit this value to keep the current mode. Valid values: CUSTOM – Use a custom launch template. To switch from
    MANAGED, also provide customLaunchTemplate. If the compute node group already uses CUSTOM and you omit
    customLaunchTemplate, the existing launch template is unchanged. MANAGED – Use a launch template created and managed
    by PCS. Omit customLaunchTemplate. Switching to this mode removes the custom launch template association but doesn't
    delete the launch template. When switching"""

    custom_launch_template: Optional[CustomLaunchTemplate] = Field(default=UNSET, alias="customLaunchTemplate")
    purchase_option: Optional[PurchaseOptionOrStr] = Field(default=UNSET, alias="purchaseOption")
    """Specifies how EC2 instances are purchased on your behalf. PCS supports On-Demand Instances, Spot Instances,
    Interruptible Capacity Reservations, On-Demand Capacity Reservations, and Amazon EC2 Capacity Blocks for ML. For
    more information, see Amazon EC2 billing and purchasing options in the Amazon Elastic Compute Cloud User Guide. For
    more information about PCS support for Capacity Blocks, see Using Amazon EC2 Capacity Blocks for ML with PCS in the
    PCS User Guide. For more information about PCS support for interruptible capacity reservations, see Using I-ODCRs
    with PCS in the PCS User Guide. C"""

    spot_options: Optional[SpotOptions] = Field(default=UNSET, alias="spotOptions")
    scaling_configuration: Optional[ScalingConfigurationRequest] = Field(default=UNSET, alias="scalingConfiguration")
    iam_instance_profile_arn: Optional[str] = Field(default=UNSET, alias="iamInstanceProfileArn")
    """The Amazon Resource Name (ARN) of the IAM instance profile used to pass an IAM role when launching EC2 instances.
    The role contained in your instance profile must have the pcs:RegisterComputeNodeGroupInstance permission and the
    role name must start with AWSPCS or must have the path /aws-pcs/. For more information, see IAM instance profiles
    for PCS in the PCS User Guide."""

    slurm_configuration: Optional[UpdateComputeNodeGroupSlurmConfigurationRequest] = Field(
        default=UNSET, alias="slurmConfiguration"
    )
    node_lifecycle_actions: Optional[UpdateNodeLifecycleActionsRequest] = Field(
        default=UNSET, alias="nodeLifecycleActions"
    )
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency
    ensures that an API request completes only once. With an idempotent request, if the original request completes
    successfully, the subsequent retries with the same client token return the result from the original successful
    request and they have no additional effect. If you don't specify a client token, the CLI and SDK automatically
    generate one for you."""


class UpdateComputeNodeGroupRequestDict(TypedDict):
    ami_id: NotRequired[str]
    security_group_ids: NotRequired[list[str]]
    ssh_key_name: NotRequired[str]
    cluster_identifier: str
    compute_node_group_identifier: str
    subnet_ids: NotRequired[list[str]]
    launch_template_mode: NotRequired[LaunchTemplateModeUpdateComputeNodeGroupRequestOrStr]
    custom_launch_template: NotRequired[CustomLaunchTemplateDict]
    purchase_option: NotRequired[PurchaseOptionOrStr]
    spot_options: NotRequired[SpotOptionsDict]
    scaling_configuration: NotRequired[ScalingConfigurationRequestDict]
    iam_instance_profile_arn: NotRequired[str]
    slurm_configuration: NotRequired[UpdateComputeNodeGroupSlurmConfigurationRequestDict]
    node_lifecycle_actions: NotRequired[UpdateNodeLifecycleActionsRequestDict]
    client_token: NotRequired[str]
