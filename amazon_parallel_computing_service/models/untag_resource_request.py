from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Resource Name (ARN) of the resource."""

    tag_keys: list[str] = Field(alias="tagKeys")
    """1 or more tag keys to remove from the resource. Specify only tag keys and not tag values."""


class UntagResourceRequestDict(TypedDict):
    resource_arn: str
    tag_keys: list[str]
