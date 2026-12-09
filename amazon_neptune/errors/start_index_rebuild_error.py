from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.client_timeout_exception import ClientTimeoutException
from ..models.concurrent_modification_exception import ConcurrentModificationException
from ..models.constraint_violation_exception import ConstraintViolationException
from ..models.method_not_allowed_exception import MethodNotAllowedException
from ..models.neptune_db_access_denied_exception import NeptuneDbAccessDeniedException
from ..models.neptune_db_resource_not_found_exception import NeptuneDbResourceNotFoundException
from ..models.too_many_requests_exception import TooManyRequestsException

StartIndexRebuildErrorBody: TypeAlias = (
    ConstraintViolationException
    | NeptuneDbAccessDeniedException
    | NeptuneDbResourceNotFoundException
    | MethodNotAllowedException
    | ClientTimeoutException
    | TooManyRequestsException
    | ConcurrentModificationException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _StartIndexRebuildError:
    def map(self, status_code: int, content: bytes) -> StartIndexRebuildErrorBody:
        match status_code:
            case 400:
                return decode_json[ConstraintViolationException](content)
            case 403:
                return decode_json[NeptuneDbAccessDeniedException](content)
            case 404:
                return decode_json[NeptuneDbResourceNotFoundException](content)
            case 405:
                return decode_json[MethodNotAllowedException](content)
            case 408:
                return decode_json[ClientTimeoutException](content)
            case 429:
                return decode_json[TooManyRequestsException](content)
            case 500:
                return decode_json[ConcurrentModificationException](content)
            case _:
                return RawError(status_code, content)


start_index_rebuild_error_mapper: Final[ErrorMapper[StartIndexRebuildErrorBody]] = _StartIndexRebuildError()
