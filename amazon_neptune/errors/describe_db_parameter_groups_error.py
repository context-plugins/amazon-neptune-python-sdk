from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeDbParameterGroupsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeDbParameterGroupsError:
    def map(self, status_code: int, content: bytes) -> DescribeDbParameterGroupsErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_db_parameter_groups_error_mapper: Final[
    ErrorMapper[DescribeDbParameterGroupsErrorBody]
] = _DescribeDbParameterGroupsError()
