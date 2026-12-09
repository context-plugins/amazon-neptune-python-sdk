from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeEventCategoriesRequest(SdkBaseModel):
    action: Literal["DescribeEventCategories"] = Field(default="DescribeEventCategories", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    source_type: Optional[str] = Field(default=UNSET, alias="SourceType")
    """The type of source that is generating the events. Valid values: db-instance | db-parameter-group |
    db-security-group | db-snapshot"""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """This parameter is not currently supported."""


class ActionDescribeEventCategoriesRequestDict(TypedDict):
    action: Literal["DescribeEventCategories"]
    version: Literal["2014-10-31"]
    source_type: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
