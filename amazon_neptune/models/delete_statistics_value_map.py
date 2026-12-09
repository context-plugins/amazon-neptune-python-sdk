from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteStatisticsValueMap(SdkBaseModel):
    active: Optional[bool] = UNSET
    """The current status of the statistics."""

    statistics_id: Optional[str] = Field(default=UNSET, alias="statisticsId")
    """The ID of the statistics generation run that is currently occurring."""


class DeleteStatisticsValueMapDict(TypedDict):
    active: NotRequired[bool]
    statistics_id: NotRequired[str]
