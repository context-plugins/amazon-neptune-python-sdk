from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyDbClusterEndpointErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyDbClusterEndpointError:
    def map(self, status_code: int, content: bytes) -> ModifyDbClusterEndpointErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_db_cluster_endpoint_error_mapper: Final[
    ErrorMapper[ModifyDbClusterEndpointErrorBody]
] = _ModifyDbClusterEndpointError()
