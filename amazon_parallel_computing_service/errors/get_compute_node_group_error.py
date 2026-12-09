from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetComputeNodeGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetComputeNodeGroupError:
    def map(self, status_code: int, content: bytes) -> GetComputeNodeGroupErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_compute_node_group_error_mapper: Final[ErrorMapper[GetComputeNodeGroupErrorBody]] = _GetComputeNodeGroupError()
