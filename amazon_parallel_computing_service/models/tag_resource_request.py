from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Resource Name (ARN) of the resource."""

    tags: dict[str, str]
    """1 or more tags added to the resource. Each tag consists of a tag key and tag value. The tag value is optional and
    can be an empty string."""


class TagResourceRequestDict(TypedDict):
    resource_arn: str
    tags: dict[str, str]
