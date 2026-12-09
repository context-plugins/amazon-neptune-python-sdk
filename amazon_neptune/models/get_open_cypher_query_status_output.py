from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .query_eval_stats import QueryEvalStats, QueryEvalStatsDict


class GetOpenCypherQueryStatusOutput(SdkBaseModel):
    query_id: Optional[str] = Field(default=UNSET, alias="queryId")
    """The unique ID of the query for which status is being returned."""

    query_string: Optional[str] = Field(default=UNSET, alias="queryString")
    """The openCypher query string."""

    query_eval_stats: Optional[QueryEvalStats] = Field(default=UNSET, alias="queryEvalStats")


class GetOpenCypherQueryStatusOutputDict(TypedDict):
    query_id: NotRequired[str]
    query_string: NotRequired[str]
    query_eval_stats: NotRequired[QueryEvalStatsDict]
