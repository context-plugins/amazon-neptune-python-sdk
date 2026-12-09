from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeEventSubscriptionsRequest(SdkBaseModel):
    action: Literal["DescribeEventSubscriptions"] = Field(default="DescribeEventSubscriptions", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    subscription_name: Optional[str] = Field(default=UNSET, alias="SubscriptionName")
    """The name of the event notification subscription you want to describe."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """This parameter is not currently supported."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, a pagination token called a marker is included in the response so that the remaining results can be
    retrieved. Default: 100 Constraints: Minimum 20, maximum 100."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous DescribeOrderableDBInstanceOptions request. If this parameter
    is specified, the response includes only records beyond the marker, up to the value specified by MaxRecords ."""


class ActionDescribeEventSubscriptionsRequestDict(TypedDict):
    action: Literal["DescribeEventSubscriptions"]
    version: Literal["2014-10-31"]
    subscription_name: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
    max_records: NotRequired[int]
    marker: NotRequired[str]
