from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.network_type import NetworkTypeOrStr


class Networking(SdkBaseModel):
    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="subnetIds")
    """The ID of the subnet where PCS creates an Elastic Network Interface (ENI) to enable communication between managed
    controllers and PCS resources. The subnet must have an available IP address, cannot reside in Outposts, Wavelength,
    or an Amazon Web Services Local Zone. Example: subnet-abcd1234"""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="securityGroupIds")
    """The list of security group IDs associated with the Elastic Network Interface (ENI) created in subnets. The
    following rules are required: Inbound rule 1 Protocol: All Ports: All Source: Self Outbound rule 1 Protocol: All
    Ports: All Destination: 0.0.0.0/0 (IPv4) or ::/0 (IPv6) Outbound rule 2 Protocol: All Ports: All Destination:
    Self"""

    network_type: Optional[NetworkTypeOrStr] = Field(default=UNSET, alias="networkType")
    """The IP address version the cluster uses. The default is IPV4."""


class NetworkingDict(TypedDict):
    subnet_ids: NotRequired[list[str]]
    security_group_ids: NotRequired[list[str]]
    network_type: NotRequired[NetworkTypeOrStr]
