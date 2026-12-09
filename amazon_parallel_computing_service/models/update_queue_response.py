from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .queue import Queue, QueueDict


class UpdateQueueResponse(SdkBaseModel):
    queue: Optional[Queue] = UNSET


class UpdateQueueResponseDict(TypedDict):
    queue: NotRequired[QueueDict]
