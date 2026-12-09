from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PromoteReadReplicaDbClusterErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PromoteReadReplicaDbClusterError:
    def map(self, status_code: int, content: bytes) -> PromoteReadReplicaDbClusterErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


promote_read_replica_db_cluster_error_mapper: Final[
    ErrorMapper[PromoteReadReplicaDbClusterErrorBody]
] = _PromoteReadReplicaDbClusterError()
