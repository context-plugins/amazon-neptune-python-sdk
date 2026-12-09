from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyDbClusterSnapshotAttributeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyDbClusterSnapshotAttributeError:
    def map(self, status_code: int, content: bytes) -> ModifyDbClusterSnapshotAttributeErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_db_cluster_snapshot_attribute_error_mapper: Final[
    ErrorMapper[ModifyDbClusterSnapshotAttributeErrorBody]
] = _ModifyDbClusterSnapshotAttributeError()
