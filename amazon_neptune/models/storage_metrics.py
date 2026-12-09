from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StorageMetrics(SdkBaseModel):
    size_in_bytes: int = Field(alias="sizeInBytes")
    """Storage size in bytes."""

    count: int
    """The number of entries."""


class StorageMetricsDict(TypedDict):
    size_in_bytes: int
    count: int
