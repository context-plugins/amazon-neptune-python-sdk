from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionRebootDbInstanceRequest(SdkBaseModel):
    action: Literal["RebootDBInstance"] = Field(default="RebootDBInstance", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_instance_identifier: str = Field(alias="DBInstanceIdentifier")
    """The DB instance identifier. This parameter is stored as a lowercase string. Constraints: Must match the
    identifier of an existing DBInstance."""

    force_failover: Optional[bool] = Field(default=UNSET, alias="ForceFailover")
    """When true, the reboot is conducted through a MultiAZ failover. Constraint: You can't specify true if the instance
    is not configured for MultiAZ."""


class ActionRebootDbInstanceRequestDict(TypedDict):
    action: Literal["RebootDBInstance"]
    version: Literal["2014-10-31"]
    db_instance_identifier: str
    force_failover: NotRequired[bool]
