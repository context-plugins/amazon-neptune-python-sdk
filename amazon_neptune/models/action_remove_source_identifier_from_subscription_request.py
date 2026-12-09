from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionRemoveSourceIdentifierFromSubscriptionRequest(SdkBaseModel):
    action: Literal["RemoveSourceIdentifierFromSubscription"] = Field(
        default="RemoveSourceIdentifierFromSubscription", alias="Action"
    )
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    subscription_name: str = Field(alias="SubscriptionName")
    """The name of the event notification subscription you want to remove a source identifier from."""

    source_identifier: str = Field(alias="SourceIdentifier")
    """The source identifier to be removed from the subscription, such as the DB instance identifier for a DB instance
    or the name of a security group."""


class ActionRemoveSourceIdentifierFromSubscriptionRequestDict(TypedDict):
    action: Literal["RemoveSourceIdentifierFromSubscription"]
    version: Literal["2014-10-31"]
    subscription_name: str
    source_identifier: str
