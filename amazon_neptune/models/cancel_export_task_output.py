from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.format import FormatOrStr
from .enums.parquet_type import ParquetTypeOrStr
from .enums.status import StatusOrStr


class CancelExportTaskOutput(SdkBaseModel):
    graph_id: str = Field(alias="graphId")
    """The source graph identifier of the cancelled export task."""

    role_arn: str = Field(alias="roleArn")
    """The ARN of the IAM role that will allow the exporting of data to the destination."""

    task_id: str = Field(alias="taskId")
    """The unique identifier of the export task."""

    status: StatusOrStr
    """The current status of the export task. The status is CANCELLING when the export task is cancelled."""

    format: FormatOrStr
    """The format of the cancelled export task."""

    destination: str
    """The Amazon S3 URI of the cancelled export task where data will be exported to."""

    kms_key_identifier: str = Field(alias="kmsKeyIdentifier")
    """The KMS key identifier of the cancelled export task."""

    parquet_type: Optional[ParquetTypeOrStr] = Field(default=UNSET, alias="parquetType")
    """The parquet type of the cancelled export task."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The reason that the export task has this status value."""


class CancelExportTaskOutputDict(TypedDict):
    graph_id: str
    role_arn: str
    task_id: str
    status: StatusOrStr
    format: FormatOrStr
    destination: str
    kms_key_identifier: str
    parquet_type: NotRequired[ParquetTypeOrStr]
    status_reason: NotRequired[str]
