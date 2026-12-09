from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .jwt_key import JwtKey, JwtKeyDict


class JwtAuth(SdkBaseModel):
    jwt_key: Optional[JwtKey] = Field(default=UNSET, alias="jwtKey")


class JwtAuthDict(TypedDict):
    jwt_key: NotRequired[JwtKeyDict]
