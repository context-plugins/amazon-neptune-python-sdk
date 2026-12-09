from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.bad_request_exception import BadRequestException
from ..models.client_timeout_exception import ClientTimeoutException
from ..models.neptune_db_access_denied_exception import NeptuneDbAccessDeniedException
from ..models.too_many_requests_exception import TooManyRequestsException

GetRdfGraphSummaryErrorBody: TypeAlias = (
    BadRequestException | NeptuneDbAccessDeniedException | ClientTimeoutException | TooManyRequestsException | RawError
)


@dataclass(frozen=True, slots=True)
class _GetRdfGraphSummaryError:
    def map(self, status_code: int, content: bytes) -> GetRdfGraphSummaryErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequestException](content)
            case 403:
                return decode_json[NeptuneDbAccessDeniedException](content)
            case 408:
                return decode_json[ClientTimeoutException](content)
            case 429:
                return decode_json[TooManyRequestsException](content)
            case _:
                return RawError(status_code, content)


get_rdf_graph_summary_error_mapper: Final[ErrorMapper[GetRdfGraphSummaryErrorBody]] = _GetRdfGraphSummaryError()
