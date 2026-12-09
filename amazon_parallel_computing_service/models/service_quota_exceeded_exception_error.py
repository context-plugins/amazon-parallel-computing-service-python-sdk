from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceQuotaExceededExceptionError(SdkBaseModel):
    message: str
    service_code: str = Field(alias="serviceCode")
    """The service code associated with the quota that was exceeded."""

    resource_id: Optional[str] = Field(default=UNSET, alias="resourceId")
    """The unique identifier of the resource that caused the quota to be exceeded."""

    resource_type: Optional[str] = Field(default=UNSET, alias="resourceType")
    """The type or category of the resource that caused the quota to be exceeded."""

    quota_code: Optional[str] = Field(default=UNSET, alias="quotaCode")
    """The quota code of the service quota that was exceeded."""


class ServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: str
    service_code: str
    resource_id: NotRequired[str]
    resource_type: NotRequired[str]
    quota_code: NotRequired[str]
