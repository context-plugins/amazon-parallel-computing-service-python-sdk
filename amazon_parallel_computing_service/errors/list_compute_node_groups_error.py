from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListComputeNodeGroupsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListComputeNodeGroupsError:
    def map(self, status_code: int, content: bytes) -> ListComputeNodeGroupsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_compute_node_groups_error_mapper: Final[
    ErrorMapper[ListComputeNodeGroupsErrorBody]
] = _ListComputeNodeGroupsError()
