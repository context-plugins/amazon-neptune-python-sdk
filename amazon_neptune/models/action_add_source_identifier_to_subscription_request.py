from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionAddSourceIdentifierToSubscriptionRequest(SdkBaseModel):
    action: Literal["AddSourceIdentifierToSubscription"] = Field(
        default="AddSourceIdentifierToSubscription", alias="Action"
    )
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    subscription_name: str = Field(alias="SubscriptionName")
    """The name of the event notification subscription you want to add a source identifier to."""

    source_identifier: str = Field(alias="SourceIdentifier")
    """The identifier of the event source to be added. Constraints: If the source type is a DB instance, then a
    DBInstanceIdentifier must be supplied. If the source type is a DB security group, a DBSecurityGroupName must be
    supplied. If the source type is a DB parameter group, a DBParameterGroupName must be supplied. If the source type is
    a DB snapshot, a DBSnapshotIdentifier must be supplied."""


class ActionAddSourceIdentifierToSubscriptionRequestDict(TypedDict):
    action: Literal["AddSourceIdentifierToSubscription"]
    version: Literal["2014-10-31"]
    subscription_name: str
    source_identifier: str
