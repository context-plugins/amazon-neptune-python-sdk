from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EventCategoriesMap(SdkBaseModel):
    source_type: Optional[str] = Field(default=UNSET, alias="SourceType")
    """The source type that the returned categories belong to"""

    event_categories: Optional[list[str]] = Field(default=UNSET, alias="EventCategories")
    """The event categories for the specified source type"""


class EventCategoriesMapDict(TypedDict):
    source_type: NotRequired[str]
    event_categories: NotRequired[list[str]]
