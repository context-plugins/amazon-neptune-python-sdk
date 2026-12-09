from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_subscription import EventSubscription, EventSubscriptionDict


class AddSourceIdentifierToSubscriptionResult(SdkBaseModel):
    event_subscription: Optional[EventSubscription] = Field(default=UNSET, alias="EventSubscription")


class AddSourceIdentifierToSubscriptionResultDict(TypedDict):
    event_subscription: NotRequired[EventSubscriptionDict]
