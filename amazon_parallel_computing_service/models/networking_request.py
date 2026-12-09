from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.network_type import NetworkTypeOrStr


class NetworkingRequest(SdkBaseModel):
    subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="subnetIds")
    """The list of subnet IDs where PCS creates an Elastic Network Interface (ENI) to enable communication between
    managed controllers and PCS resources. Subnet IDs have the form subnet-0123456789abcdef0. Subnets can't be in
    Outposts, Wavelength or an Amazon Web Services Local Zone. PCS currently supports only 1 subnet in this list."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="securityGroupIds")
    """A list of security group IDs associated with the Elastic Network Interface (ENI) created in subnets."""

    network_type: Optional[NetworkTypeOrStr] = Field(default=UNSET, alias="networkType")
    """The IP address version the cluster uses. The default is IPV4."""


class NetworkingRequestDict(TypedDict):
    subnet_ids: NotRequired[list[str]]
    security_group_ids: NotRequired[list[str]]
    network_type: NotRequired[NetworkTypeOrStr]
