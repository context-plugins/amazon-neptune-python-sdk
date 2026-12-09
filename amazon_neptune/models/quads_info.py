from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .storage_metrics import StorageMetrics, StorageMetricsDict


class QuadsInfo(SdkBaseModel):
    spog: Optional[StorageMetrics] = Field(default=UNSET, alias="SPOG")
    pogs: Optional[StorageMetrics] = Field(default=UNSET, alias="POGS")
    gpso: Optional[StorageMetrics] = Field(default=UNSET, alias="GPSO")
    osgp: Optional[StorageMetrics] = Field(default=UNSET, alias="OSGP")
    pzsog: Optional[StorageMetrics] = Field(default=UNSET, alias="PZSOG")


class QuadsInfoDict(TypedDict):
    spog: NotRequired[StorageMetricsDict]
    pogs: NotRequired[StorageMetricsDict]
    gpso: NotRequired[StorageMetricsDict]
    osgp: NotRequired[StorageMetricsDict]
    pzsog: NotRequired[StorageMetricsDict]
