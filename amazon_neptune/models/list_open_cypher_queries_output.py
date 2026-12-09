from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .gremlin_query_status import GremlinQueryStatus, GremlinQueryStatusDict


class ListOpenCypherQueriesOutput(SdkBaseModel):
    accepted_query_count: Optional[int] = Field(default=UNSET, alias="acceptedQueryCount")
    """The number of queries that have been accepted but not yet completed, including queries in the queue."""

    running_query_count: Optional[int] = Field(default=UNSET, alias="runningQueryCount")
    """The number of currently running openCypher queries."""

    queries: Optional[list[GremlinQueryStatus]] = UNSET
    """A list of current openCypher queries."""


class ListOpenCypherQueriesOutputDict(TypedDict):
    accepted_query_count: NotRequired[int]
    running_query_count: NotRequired[int]
    queries: NotRequired[list[GremlinQueryStatusDict]]
