from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.conflict_exception import ConflictException
from ..models.internal_server_exception import InternalServerException
from ..models.resource_not_found_exception import ResourceNotFoundException
from ..models.throttling_exception import ThrottlingException
from ..models.validation_exception_amazon_neptune_exporttasks_api import ValidationExceptionAmazonNeptuneExporttasksApi

CancelExportTaskErrorBody: TypeAlias = (
    ValidationExceptionAmazonNeptuneExporttasksApi
    | ResourceNotFoundException
    | ConflictException
    | ThrottlingException
    | InternalServerException
    | RawError
)


@dataclass(frozen=True, slots=True)
class _CancelExportTaskError:
    def map(self, status_code: int, content: bytes) -> CancelExportTaskErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationExceptionAmazonNeptuneExporttasksApi](content)
            case 404:
                return decode_json[ResourceNotFoundException](content)
            case 409:
                return decode_json[ConflictException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


cancel_export_task_error_mapper: Final[ErrorMapper[CancelExportTaskErrorBody]] = _CancelExportTaskError()
