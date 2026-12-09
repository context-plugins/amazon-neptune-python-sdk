from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_subscription import EventSubscription, EventSubscriptionDict


class EventSubscriptionsMessage(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous DescribeOrderableDBInstanceOptions request. If this parameter
    is specified, the response includes only records beyond the marker, up to the value specified by MaxRecords."""

    event_subscriptions_list: Optional[list[EventSubscription]] = Field(default=UNSET, alias="EventSubscriptionsList")
    """A list of EventSubscriptions data types."""


class EventSubscriptionsMessageDict(TypedDict):
    marker: NotRequired[str]
    event_subscriptions_list: NotRequired[list[EventSubscriptionDict]]
