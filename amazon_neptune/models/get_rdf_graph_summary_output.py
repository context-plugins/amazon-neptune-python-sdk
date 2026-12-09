from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rdf_graph_summary_value_map import RdfGraphSummaryValueMap, RdfGraphSummaryValueMapDict


class GetRdfGraphSummaryOutput(SdkBaseModel):
    status_code: Optional[int] = Field(default=UNSET, alias="statusCode")
    """The HTTP return code of the request. If the request succeeded, the code is 200."""

    payload: Optional[RdfGraphSummaryValueMap] = UNSET


class GetRdfGraphSummaryOutputDict(TypedDict):
    status_code: NotRequired[int]
    payload: NotRequired[RdfGraphSummaryValueMapDict]
