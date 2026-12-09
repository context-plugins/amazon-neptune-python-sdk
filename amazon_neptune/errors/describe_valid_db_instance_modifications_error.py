from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeValidDbInstanceModificationsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeValidDbInstanceModificationsError:
    def map(self, status_code: int, content: bytes) -> DescribeValidDbInstanceModificationsErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_valid_db_instance_modifications_error_mapper: Final[
    ErrorMapper[DescribeValidDbInstanceModificationsErrorBody]
] = _DescribeValidDbInstanceModificationsError()
