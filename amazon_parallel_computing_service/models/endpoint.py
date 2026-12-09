from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class Endpoint(SdkBaseModel):
    type_: TypeOrStr = Field(alias="type")
    """Indicates the type of endpoint running at the specific IP address."""

    private_ip_address: str = Field(alias="privateIpAddress")
    """For clusters that use IPv4, this is the endpoint's private IP address. Example: 10.1.2.3 For clusters configured
    to use IPv6, this is an empty string."""

    public_ip_address: Optional[str] = Field(default=UNSET, alias="publicIpAddress")
    """The endpoint's public IP address. Example: 192.0.2.1"""

    ipv6_address: Optional[str] = Field(default=UNSET, alias="ipv6Address")
    """The endpoint's IPv6 address. Example: 2001:db8::1"""

    port: str
    """The endpoint's connection port number. Example: 1234"""


class EndpointDict(TypedDict):
    type_: TypeOrStr
    private_ip_address: str
    public_ip_address: NotRequired[str]
    ipv6_address: NotRequired[str]
    port: str
