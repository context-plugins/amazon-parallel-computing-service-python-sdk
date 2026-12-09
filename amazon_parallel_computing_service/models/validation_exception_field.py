from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ValidationExceptionField(SdkBaseModel):
    name: str
    """The name of the exception."""

    message: str
    """The message body of the exception."""


class ValidationExceptionFieldDict(TypedDict):
    name: str
    message: str
