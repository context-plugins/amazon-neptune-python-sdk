from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionModifyDbSubnetGroupRequest(SdkBaseModel):
    action: Literal["ModifyDBSubnetGroup"] = Field(default="ModifyDBSubnetGroup", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_subnet_group_name: str = Field(alias="DBSubnetGroupName")
    """The name for the DB subnet group. This value is stored as a lowercase string. You can't modify the default subnet
    group. Constraints: Must match the name of an existing DBSubnetGroup. Must not be default. Example: mySubnetgroup"""

    db_subnet_group_description: Optional[str] = Field(default=UNSET, alias="DBSubnetGroupDescription")
    """The description for the DB subnet group."""

    subnet_ids: list[str] = Field(alias="SubnetIds")
    """The EC2 subnet IDs for the DB subnet group."""


class ActionModifyDbSubnetGroupRequestDict(TypedDict):
    action: Literal["ModifyDBSubnetGroup"]
    version: Literal["2014-10-31"]
    db_subnet_group_name: str
    db_subnet_group_description: NotRequired[str]
    subnet_ids: list[str]
