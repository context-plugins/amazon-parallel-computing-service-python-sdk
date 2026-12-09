from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CustomLaunchTemplate(SdkBaseModel):
    id: str
    """The ID of the EC2 launch template to use to provision instances. Specify this value together with version.
    Example: lt-xxxx"""

    version: str
    """The version of the EC2 launch template to use to provision instances. Specify this value together with id."""


class CustomLaunchTemplateDict(TypedDict):
    id: str
    version: str
