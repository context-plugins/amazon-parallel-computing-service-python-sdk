from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceConfig(SdkBaseModel):
    instance_type: Optional[str] = Field(default=UNSET, alias="instanceType")
    """The EC2 instance type that PCS can provision in the compute node group. Example: t2.xlarge"""


class InstanceConfigDict(TypedDict):
    instance_type: NotRequired[str]
