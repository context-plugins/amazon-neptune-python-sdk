from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .propertygraph_summary_value_map import PropertygraphSummaryValueMap, PropertygraphSummaryValueMapDict


class GetPropertygraphSummaryOutput(SdkBaseModel):
    status_code: Optional[int] = Field(default=UNSET, alias="statusCode")
    """The HTTP return code of the request. If the request succeeded, the code is 200."""

    payload: Optional[PropertygraphSummaryValueMap] = UNSET


class GetPropertygraphSummaryOutputDict(TypedDict):
    status_code: NotRequired[int]
    payload: NotRequired[PropertygraphSummaryValueMapDict]
