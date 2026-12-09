from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeDbClusterSnapshotAttributesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeDbClusterSnapshotAttributesError:
    def map(self, status_code: int, content: bytes) -> DescribeDbClusterSnapshotAttributesErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_db_cluster_snapshot_attributes_error_mapper: Final[
    ErrorMapper[DescribeDbClusterSnapshotAttributesErrorBody]
] = _DescribeDbClusterSnapshotAttributesError()
