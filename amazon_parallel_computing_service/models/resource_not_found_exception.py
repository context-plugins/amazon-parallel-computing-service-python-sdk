from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ResourceNotFoundException(SdkBaseModel):
    message: str
    resource_id: str = Field(alias="resourceId")
    """The unique identifier of the resource that was not found."""

    resource_type: str = Field(alias="resourceType")
    """The type or category of the resource that was not found."""


class ResourceNotFoundExceptionDict(TypedDict):
    message: str
    resource_id: str
    resource_type: str
