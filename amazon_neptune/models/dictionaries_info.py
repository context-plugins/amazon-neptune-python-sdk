from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .storage_metrics import StorageMetrics, StorageMetricsDict


class DictionariesInfo(SdkBaseModel):
    total: Optional[StorageMetrics] = UNSET
    blobs: Optional[StorageMetrics] = UNSET


class DictionariesInfoDict(TypedDict):
    total: NotRequired[StorageMetricsDict]
    blobs: NotRequired[StorageMetricsDict]
