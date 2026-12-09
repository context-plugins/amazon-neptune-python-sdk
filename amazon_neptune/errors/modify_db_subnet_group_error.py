from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyDbSubnetGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyDbSubnetGroupError:
    def map(self, status_code: int, content: bytes) -> ModifyDbSubnetGroupErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_db_subnet_group_error_mapper: Final[ErrorMapper[ModifyDbSubnetGroupErrorBody]] = _ModifyDbSubnetGroupError()
