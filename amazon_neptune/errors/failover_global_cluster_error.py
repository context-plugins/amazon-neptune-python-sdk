from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

FailoverGlobalClusterErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _FailoverGlobalClusterError:
    def map(self, status_code: int, content: bytes) -> FailoverGlobalClusterErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


failover_global_cluster_error_mapper: Final[ErrorMapper[FailoverGlobalClusterErrorBody]] = _FailoverGlobalClusterError()
