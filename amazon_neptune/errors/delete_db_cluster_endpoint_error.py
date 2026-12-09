from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteDbClusterEndpointErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteDbClusterEndpointError:
    def map(self, status_code: int, content: bytes) -> DeleteDbClusterEndpointErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_db_cluster_endpoint_error_mapper: Final[
    ErrorMapper[DeleteDbClusterEndpointErrorBody]
] = _DeleteDbClusterEndpointError()
