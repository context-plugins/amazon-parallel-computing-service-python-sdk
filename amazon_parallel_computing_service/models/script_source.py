from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ScriptSource(SdkBaseModel):
    script_location: str = Field(alias="scriptLocation")
    """The location of the script. Specify either an Amazon S3 URI in the format s3://bucket-name/key or an HTTPS
    URL."""

    s3_version_id: Optional[str] = Field(default=UNSET, alias="s3VersionId")
    """The Amazon S3 version ID of the script. Use this value to pin the script to a specific version in a versioned
    Amazon S3 bucket. This value is only valid when scriptLocation is an Amazon S3 URI."""

    checksum: Optional[str] = UNSET
    """The SHA-256 checksum of the script content, as a 64-character hexadecimal string. This value is optional. When
    specified, PCS uses this value to verify the integrity of the downloaded script."""


class ScriptSourceDict(TypedDict):
    script_location: str
    s3_version_id: NotRequired[str]
    checksum: NotRequired[str]
