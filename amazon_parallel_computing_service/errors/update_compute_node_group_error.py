from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateComputeNodeGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateComputeNodeGroupError:
    def map(self, status_code: int, content: bytes) -> UpdateComputeNodeGroupErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_compute_node_group_error_mapper: Final[
    ErrorMapper[UpdateComputeNodeGroupErrorBody]
] = _UpdateComputeNodeGroupError()
