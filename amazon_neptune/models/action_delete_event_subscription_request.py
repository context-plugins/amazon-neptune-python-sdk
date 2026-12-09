from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteEventSubscriptionRequest(SdkBaseModel):
    action: Literal["DeleteEventSubscription"] = Field(default="DeleteEventSubscription", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    subscription_name: str = Field(alias="SubscriptionName")
    """The name of the event notification subscription you want to delete."""


class ActionDeleteEventSubscriptionRequestDict(TypedDict):
    action: Literal["DeleteEventSubscription"]
    version: Literal["2014-10-31"]
    subscription_name: str
