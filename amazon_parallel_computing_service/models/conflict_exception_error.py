from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ConflictExceptionError(SdkBaseModel):
    message: str
    resource_id: str = Field(alias="resourceId")
    """The unique identifier of the resource that caused the conflict exception."""

    resource_type: str = Field(alias="resourceType")
    """The type or category of the resource that caused the conflict exception."
    """


class ConflictExceptionErrorDict(TypedDict):
    message: str
    resource_id: str
    resource_type: str
