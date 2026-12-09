from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .queue import Queue, QueueDict


class GetQueueResponse(SdkBaseModel):
    queue: Optional[Queue] = UNSET


class GetQueueResponseDict(TypedDict):
    queue: NotRequired[QueueDict]
