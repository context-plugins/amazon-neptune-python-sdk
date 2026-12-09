from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UndoLogsMetrics(SdkBaseModel):
    size_in_bytes: int = Field(alias="sizeInBytes")
    """The total size of the undo logs in bytes."""

    list_size: int = Field(alias="listSize")
    """The number of entries in the undo log list."""


class UndoLogsMetricsDict(TypedDict):
    size_in_bytes: int
    list_size: int
