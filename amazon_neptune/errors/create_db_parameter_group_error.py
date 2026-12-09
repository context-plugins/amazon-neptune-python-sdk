from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateDbParameterGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateDbParameterGroupError:
    def map(self, status_code: int, content: bytes) -> CreateDbParameterGroupErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_db_parameter_group_error_mapper: Final[
    ErrorMapper[CreateDbParameterGroupErrorBody]
] = _CreateDbParameterGroupError()
