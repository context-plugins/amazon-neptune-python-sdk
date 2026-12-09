from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeDbClusterParameterGroupsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeDbClusterParameterGroupsError:
    def map(self, status_code: int, content: bytes) -> DescribeDbClusterParameterGroupsErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_db_cluster_parameter_groups_error_mapper: Final[
    ErrorMapper[DescribeDbClusterParameterGroupsErrorBody]
] = _DescribeDbClusterParameterGroupsError()
