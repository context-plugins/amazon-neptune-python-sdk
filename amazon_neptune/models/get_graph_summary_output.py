from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .graph_data_summary import GraphDataSummary, GraphDataSummaryDict


class GetGraphSummaryOutput(SdkBaseModel):
    version: Optional[str] = UNSET
    """Display the version of this tool."""

    last_statistics_computation_time: Optional[str] = Field(default=UNSET, alias="lastStatisticsComputationTime")
    """The timestamp, in ISO 8601 format, of the time at which Neptune Analytics last computed statistics."""

    graph_summary: Optional[GraphDataSummary] = Field(default=UNSET, alias="graphSummary")


class GetGraphSummaryOutputDict(TypedDict):
    version: NotRequired[str]
    last_statistics_computation_time: NotRequired[str]
    graph_summary: NotRequired[GraphDataSummaryDict]
