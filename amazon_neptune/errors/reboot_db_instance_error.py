from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RebootDbInstanceErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RebootDbInstanceError:
    def map(self, status_code: int, content: bytes) -> RebootDbInstanceErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


reboot_db_instance_error_mapper: Final[ErrorMapper[RebootDbInstanceErrorBody]] = _RebootDbInstanceError()
