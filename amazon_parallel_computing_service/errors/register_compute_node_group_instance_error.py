from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RegisterComputeNodeGroupInstanceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RegisterComputeNodeGroupInstanceError:
    def map(self, status_code: int, content: bytes) -> RegisterComputeNodeGroupInstanceErrorBody:
        match status_code:
            case 403 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


register_compute_node_group_instance_error_mapper: Final[
    ErrorMapper[RegisterComputeNodeGroupInstanceErrorBody]
] = _RegisterComputeNodeGroupInstanceError()
