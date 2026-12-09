from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .propertygraph_summary import PropertygraphSummary, PropertygraphSummaryDict


class PropertygraphSummaryValueMap(SdkBaseModel):
    version: Optional[str] = UNSET
    """The version of this graph summary response."""

    last_statistics_computation_time: Optional[str] = Field(default=UNSET, alias="lastStatisticsComputationTime")
    """The timestamp, in ISO 8601 format, of the time at which Neptune last computed statistics."""

    graph_summary: Optional[PropertygraphSummary] = Field(default=UNSET, alias="graphSummary")


class PropertygraphSummaryValueMapDict(TypedDict):
    version: NotRequired[str]
    last_statistics_computation_time: NotRequired[str]
    graph_summary: NotRequired[PropertygraphSummaryDict]
