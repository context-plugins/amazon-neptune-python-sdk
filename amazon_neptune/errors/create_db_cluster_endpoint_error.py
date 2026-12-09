from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateDbClusterEndpointErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateDbClusterEndpointError:
    def map(self, status_code: int, content: bytes) -> CreateDbClusterEndpointErrorBody:
        match status_code:
            case 400 | 403 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_db_cluster_endpoint_error_mapper: Final[
    ErrorMapper[CreateDbClusterEndpointErrorBody]
] = _CreateDbClusterEndpointError()
