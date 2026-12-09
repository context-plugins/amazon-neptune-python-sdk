from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.format_variant_vurjyk import FormatVariantVurjykOrStr
from .enums.parquet_type_variant_vtecyg import ParquetTypeVariantVtecygOrStr
from .enums.status_variant_lfgxnf import StatusVariantLfgxnfOrStr
from .export_filter import ExportFilter, ExportFilterDict
from .export_task_details import ExportTaskDetails, ExportTaskDetailsDict


class GetExportTaskOutput(SdkBaseModel):
    graph_id: str = Field(alias="graphId")
    """The source graph identifier of the export task."""

    role_arn: str = Field(alias="roleArn")
    """The ARN of the IAM role that will allow data to be exported to the destination."""

    task_id: str = Field(alias="taskId")
    """The unique identifier of the export task."""

    status: StatusVariantLfgxnfOrStr
    """The current status of the export task."""

    format: FormatVariantVurjykOrStr
    """The format of the export task."""

    destination: str
    """The Amazon S3 URI of the export task where data will be exported."""

    kms_key_identifier: str = Field(alias="kmsKeyIdentifier")
    """The KMS key identifier of the export task."""

    parquet_type: Optional[ParquetTypeVariantVtecygOrStr] = Field(default=UNSET, alias="parquetType")
    """The parquet type of the export task."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The reason that the export task has this status value."""

    export_task_details: Optional[ExportTaskDetails] = Field(default=UNSET, alias="exportTaskDetails")
    export_filter: Optional[ExportFilter] = Field(default=UNSET, alias="exportFilter")


class GetExportTaskOutputDict(TypedDict):
    graph_id: str
    role_arn: str
    task_id: str
    status: StatusVariantLfgxnfOrStr
    format: FormatVariantVurjykOrStr
    destination: str
    kms_key_identifier: str
    parquet_type: NotRequired[ParquetTypeVariantVtecygOrStr]
    status_reason: NotRequired[str]
    export_task_details: NotRequired[ExportTaskDetailsDict]
    export_filter: NotRequired[ExportFilterDict]
