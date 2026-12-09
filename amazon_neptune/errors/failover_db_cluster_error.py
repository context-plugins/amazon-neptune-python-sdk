from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

FailoverDbClusterErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _FailoverDbClusterError:
    def map(self, status_code: int, content: bytes) -> FailoverDbClusterErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


failover_db_cluster_error_mapper: Final[ErrorMapper[FailoverDbClusterErrorBody]] = _FailoverDbClusterError()
