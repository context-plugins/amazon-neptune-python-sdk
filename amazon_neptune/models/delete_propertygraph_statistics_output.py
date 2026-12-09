from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delete_statistics_value_map import DeleteStatisticsValueMap, DeleteStatisticsValueMapDict


class DeletePropertygraphStatisticsOutput(SdkBaseModel):
    status_code: Optional[int] = Field(default=UNSET, alias="statusCode")
    """The HTTP response code: 200 if the delete was successful, or 204 if there were no statistics to delete."""

    status: Optional[str] = UNSET
    """The cancel status."""

    payload: Optional[DeleteStatisticsValueMap] = UNSET


class DeletePropertygraphStatisticsOutputDict(TypedDict):
    status_code: NotRequired[int]
    status: NotRequired[str]
    payload: NotRequired[DeleteStatisticsValueMapDict]
