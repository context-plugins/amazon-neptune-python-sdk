from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_categories_map import EventCategoriesMap, EventCategoriesMapDict


class EventCategoriesMessage(SdkBaseModel):
    event_categories_map_list: Optional[list[EventCategoriesMap]] = Field(default=UNSET, alias="EventCategoriesMapList")
    """A list of EventCategoriesMap data types."""


class EventCategoriesMessageDict(TypedDict):
    event_categories_map_list: NotRequired[list[EventCategoriesMapDict]]
