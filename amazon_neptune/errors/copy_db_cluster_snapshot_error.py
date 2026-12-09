from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CopyDbClusterSnapshotErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CopyDbClusterSnapshotError:
    def map(self, status_code: int, content: bytes) -> CopyDbClusterSnapshotErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


copy_db_cluster_snapshot_error_mapper: Final[
    ErrorMapper[CopyDbClusterSnapshotErrorBody]
] = _CopyDbClusterSnapshotError()
