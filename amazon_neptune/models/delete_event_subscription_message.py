from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteEventSubscriptionMessage(SdkBaseModel):
    subscription_name: str = Field(alias="SubscriptionName")
    """The name of the event notification subscription you want to delete."""


class DeleteEventSubscriptionMessageDict(TypedDict):
    subscription_name: str
