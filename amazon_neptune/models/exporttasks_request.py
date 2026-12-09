from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.format_variant_vurjyk import FormatVariantVurjykOrStr
from .enums.parquet_type_variant_vtecyg import ParquetTypeVariantVtecygOrStr
from .export_filter import ExportFilter, ExportFilterDict


class ExporttasksRequest(SdkBaseModel):
    graph_identifier: str = Field(alias="graphIdentifier")
    """The source graph identifier of the export task."""

    role_arn: str = Field(alias="roleArn")
    """The ARN of the IAM role that will allow data to be exported to the destination."""

    format: FormatVariantVurjykOrStr
    """The format of the export task."""

    destination: str
    """The Amazon S3 URI where data will be exported to."""

    kms_key_identifier: str = Field(alias="kmsKeyIdentifier")
    """The KMS key identifier of the export task."""

    parquet_type: Optional[ParquetTypeVariantVtecygOrStr] = Field(default=UNSET, alias="parquetType")
    """The parquet type of the export task."""

    export_filter: Optional[ExportFilter] = Field(default=UNSET, alias="exportFilter")
    tags: Optional[dict[str, str]] = UNSET
    """Tags to be applied to the export task."""


class ExporttasksRequestDict(TypedDict):
    graph_identifier: str
    role_arn: str
    format: FormatVariantVurjykOrStr
    destination: str
    kms_key_identifier: str
    parquet_type: NotRequired[ParquetTypeVariantVtecygOrStr]
    export_filter: NotRequired[ExportFilterDict]
    tags: NotRequired[dict[str, str]]
