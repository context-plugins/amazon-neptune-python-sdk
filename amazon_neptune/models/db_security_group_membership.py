from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbSecurityGroupMembership(SdkBaseModel):
    db_security_group_name: Optional[str] = Field(default=UNSET, alias="DBSecurityGroupName")
    """The name of the DB security group."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The status of the DB security group."""


class DbSecurityGroupMembershipDict(TypedDict):
    db_security_group_name: NotRequired[str]
    status: NotRequired[str]
