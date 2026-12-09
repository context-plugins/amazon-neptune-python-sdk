from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.client_timeout_exception import ClientTimeoutException
from ..models.constraint_violation_exception import ConstraintViolationException
from ..models.internal_failure_exception import InternalFailureException
from ..models.method_not_allowed_exception import MethodNotAllowedException
from ..models.neptune_db_access_denied_exception import NeptuneDbAccessDeniedException
from ..models.too_many_requests_exception import TooManyRequestsException

ListIndexRebuildsErrorBody: TypeAlias = (
    ConstraintViolationException
    | NeptuneDbAccessDeniedException
    | MethodNotAllowedException
    | ClientTimeoutException
    | TooManyRequestsException
    | InternalFailureException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _ListIndexRebuildsError:
    def map(self, status_code: int, content: bytes) -> ListIndexRebuildsErrorBody:
        match status_code:
            case 400:
                return decode_json[ConstraintViolationException](content)
            case 403:
                return decode_json[NeptuneDbAccessDeniedException](content)
            case 405:
                return decode_json[MethodNotAllowedException](content)
            case 408:
                return decode_json[ClientTimeoutException](content)
            case 429:
                return decode_json[TooManyRequestsException](content)
            case 500:
                return decode_json[InternalFailureException](content)
            case _:
                return RawError(status_code, content)


list_index_rebuilds_error_mapper: Final[ErrorMapper[ListIndexRebuildsErrorBody]] = _ListIndexRebuildsError()
