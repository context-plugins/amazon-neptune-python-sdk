from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeDbParametersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeDbParametersError:
    def map(self, status_code: int, content: bytes) -> DescribeDbParametersErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_db_parameters_error_mapper: Final[ErrorMapper[DescribeDbParametersErrorBody]] = _DescribeDbParametersError()
