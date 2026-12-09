from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DomainMembership(SdkBaseModel):
    domain: Optional[str] = Field(default=UNSET, alias="Domain")
    """The identifier of the Active Directory Domain."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The status of the DB instance's Active Directory Domain membership, such as joined, pending-join, failed etc)."""

    fqdn: Optional[str] = Field(default=UNSET, alias="FQDN")
    """The fully qualified domain name of the Active Directory Domain."""

    iam_role_name: Optional[str] = Field(default=UNSET, alias="IAMRoleName")
    """The name of the IAM role to be used when making API calls to the Directory Service."""


class DomainMembershipDict(TypedDict):
    domain: NotRequired[str]
    status: NotRequired[str]
    fqdn: NotRequired[str]
    iam_role_name: NotRequired[str]
