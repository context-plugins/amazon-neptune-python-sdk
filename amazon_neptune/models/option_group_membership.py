from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OptionGroupMembership(SdkBaseModel):
    option_group_name: Optional[str] = Field(default=UNSET, alias="OptionGroupName")
    """Not supported by Neptune."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """Not supported by Neptune."""


class OptionGroupMembershipDict(TypedDict):
    option_group_name: NotRequired[str]
    status: NotRequired[str]
