from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .export_task_summary import ExportTaskSummary, ExportTaskSummaryDict


class ListExportTasksOutput(SdkBaseModel):
    tasks: list[ExportTaskSummary]
    """The requested list of export tasks."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Pagination token used to paginate output."""


class ListExportTasksOutputDict(TypedDict):
    tasks: list[ExportTaskSummaryDict]
    next_token: NotRequired[str]
