from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.scope import ScopeOrStr
from .enums.status_amazon_neptune_storage_api import StatusAmazonNeptuneStorageApiOrStr
from .enums.write_buffer_size_amazon_neptune_storage_api import WriteBufferSizeAmazonNeptuneStorageApiOrStr


class GetIndexRebuildStatusOutput(SdkBaseModel):
    status: StatusAmazonNeptuneStorageApiOrStr
    """The current status of the rebuild operation. See RebuildStatus for possible values: PREPARING, REBUILDING,
    COMPLETED, FAILED, CANCELLING or CANCELLED."""

    scope: ScopeOrStr
    """The scope of the rebuild operation. See Scope for possible values: ALL, QUADS, or DICTIONARIES."""

    concurrency: int
    """The concurrency in effect for this rebuild, as echoed from the original StartIndexRebuild request."""

    write_buffer_size: WriteBufferSizeAmazonNeptuneStorageApiOrStr = Field(alias="writeBufferSize")
    """The WriteBufferSize in effect for this rebuild, as echoed from the original StartIndexRebuild request."""

    start_time: str = Field(alias="startTime")
    """The ISO-8601 timestamp indicating when the index rebuild operation started."""

    progress_percentage: int = Field(alias="progressPercentage")
    """The percentage of the index rebuild operation that has been completed, expressed as an integer from 0 to 100."""

    estimated_end_time: Optional[str] = Field(default=UNSET, alias="estimatedEndTime")
    """The estimated ISO-8601 timestamp for when the index rebuild operation will complete. The estimate may change as
    the operation progresses."""

    end_time: Optional[str] = Field(default=UNSET, alias="endTime")
    """The ISO-8601 timestamp indicating when the index rebuild operation completed. This field is only present when the
    operation has completed (status is COMPLETED, FAILED, or CANCELLED)."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="failureReason")
    """The reason for the failure, if the rebuild operation failed. This field is only populated when the status is
    FAILED."""


class GetIndexRebuildStatusOutputDict(TypedDict):
    status: StatusAmazonNeptuneStorageApiOrStr
    scope: ScopeOrStr
    concurrency: int
    write_buffer_size: WriteBufferSizeAmazonNeptuneStorageApiOrStr
    start_time: str
    progress_percentage: int
    estimated_end_time: NotRequired[str]
    end_time: NotRequired[str]
    failure_reason: NotRequired[str]
