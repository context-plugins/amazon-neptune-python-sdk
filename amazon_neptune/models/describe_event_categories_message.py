from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class DescribeEventCategoriesMessage(SdkBaseModel):
    source_type: Optional[str] = Field(default=UNSET, alias="SourceType")
    """The type of source that is generating the events. Valid values: db-instance | db-parameter-group |
    db-security-group | db-snapshot"""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """This parameter is not currently supported."""


class DescribeEventCategoriesMessageDict(TypedDict):
    source_type: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
