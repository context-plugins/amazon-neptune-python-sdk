from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dictionaries_info import DictionariesInfo, DictionariesInfoDict
from .quads_indexes_info import QuadsIndexesInfo, QuadsIndexesInfoDict
from .storage_metrics import StorageMetrics, StorageMetricsDict
from .undo_logs_metrics import UndoLogsMetrics, UndoLogsMetricsDict


class GetStorageOutput(SdkBaseModel):
    total_storage_bytes_used: Optional[int] = Field(default=UNSET, alias="totalStorageBytesUsed")
    """The approximate total amount of storage used by the Neptune database instance, in bytes."""

    quads: Optional[QuadsIndexesInfo] = UNSET
    dictionaries: Optional[DictionariesInfo] = UNSET
    undo_logs: Optional[UndoLogsMetrics] = Field(default=UNSET, alias="undoLogs")
    streams: Optional[StorageMetrics] = UNSET
    dfe_statistics: Optional[StorageMetrics] = Field(default=UNSET, alias="dfeStatistics")
    schema_value: Optional[StorageMetrics] = Field(default=UNSET, alias="schema")
    internals: Optional[StorageMetrics] = UNSET


class GetStorageOutputDict(TypedDict):
    total_storage_bytes_used: NotRequired[int]
    quads: NotRequired[QuadsIndexesInfoDict]
    dictionaries: NotRequired[DictionariesInfoDict]
    undo_logs: NotRequired[UndoLogsMetricsDict]
    streams: NotRequired[StorageMetricsDict]
    dfe_statistics: NotRequired[StorageMetricsDict]
    schema_value: NotRequired[StorageMetricsDict]
    internals: NotRequired[StorageMetricsDict]
