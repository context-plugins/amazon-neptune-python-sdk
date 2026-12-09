from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rdf_graph_summary import RdfGraphSummary, RdfGraphSummaryDict


class RdfGraphSummaryValueMap(SdkBaseModel):
    version: Optional[str] = UNSET
    """The version of this graph summary response."""

    last_statistics_computation_time: Optional[str] = Field(default=UNSET, alias="lastStatisticsComputationTime")
    """The timestamp, in ISO 8601 format, of the time at which Neptune last computed statistics."""

    graph_summary: Optional[RdfGraphSummary] = Field(default=UNSET, alias="graphSummary")


class RdfGraphSummaryValueMapDict(TypedDict):
    version: NotRequired[str]
    last_statistics_computation_time: NotRequired[str]
    graph_summary: NotRequired[RdfGraphSummaryDict]
