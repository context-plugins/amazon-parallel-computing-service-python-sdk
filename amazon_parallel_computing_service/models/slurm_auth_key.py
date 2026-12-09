from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SlurmAuthKey(SdkBaseModel):
    secret_arn: str = Field(alias="secretArn")
    """The Amazon Resource Name (ARN) of the shared Slurm key."""

    secret_version: str = Field(alias="secretVersion")
    """The version of the shared Slurm key."""


class SlurmAuthKeyDict(TypedDict):
    secret_arn: str
    secret_version: str
