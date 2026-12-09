from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExportTaskDetails(SdkBaseModel):
    start_time: str = Field(alias="startTime")
    """The start time of the export task."""

    time_elapsed_seconds: int = Field(alias="timeElapsedSeconds")
    """The time elapsed, in seconds, since the start time of the export task."""

    progress_percentage: int = Field(alias="progressPercentage")
    """The number of progress percentage of the export task."""

    num_vertices_written: Optional[int] = Field(default=UNSET, alias="numVerticesWritten")
    """The number of exported vertices."""

    num_edges_written: Optional[int] = Field(default=UNSET, alias="numEdgesWritten")
    """The number of exported edges."""


class ExportTaskDetailsDict(TypedDict):
    start_time: str
    time_elapsed_seconds: int
    progress_percentage: int
    num_vertices_written: NotRequired[int]
    num_edges_written: NotRequired[int]
