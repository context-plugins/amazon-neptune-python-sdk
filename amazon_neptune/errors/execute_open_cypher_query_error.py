from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.bad_request_exception import BadRequestException
from ..models.cancelled_by_maintenance_exception import CancelledByMaintenanceException
from ..models.client_timeout_exception import ClientTimeoutException
from ..models.too_many_requests_exception import TooManyRequestsException

ExecuteOpenCypherQueryErrorBody: TypeAlias = (
    BadRequestException | ClientTimeoutException | TooManyRequestsException | CancelledByMaintenanceException | RawError
)


@dataclass(frozen=True, slots=True)
class _ExecuteOpenCypherQueryError:
    def map(self, status_code: int, content: bytes) -> ExecuteOpenCypherQueryErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequestException](content)
            case 408:
                return decode_json[ClientTimeoutException](content)
            case 429:
                return decode_json[TooManyRequestsException](content)
            case 500:
                return decode_json[CancelledByMaintenanceException](content)
            case _:
                return RawError(status_code, content)


execute_open_cypher_query_error_mapper: Final[
    ErrorMapper[ExecuteOpenCypherQueryErrorBody]
] = _ExecuteOpenCypherQueryError()
