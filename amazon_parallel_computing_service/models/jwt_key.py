from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class JwtKey(SdkBaseModel):
    secret_arn: str = Field(alias="secretArn")
    """The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret containing the JWT key."""

    secret_version: str = Field(alias="secretVersion")
    """The version of the Amazon Web Services Secrets Manager secret containing the JWT key."""


class JwtKeyDict(TypedDict):
    secret_arn: str
    secret_version: str
