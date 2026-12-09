from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .queue import Queue, QueueDict


class CreateQueueResponse(SdkBaseModel):
    queue: Optional[Queue] = UNSET


class CreateQueueResponseDict(TypedDict):
    queue: NotRequired[QueueDict]
