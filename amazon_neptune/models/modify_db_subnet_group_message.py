from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyDbSubnetGroupMessage(SdkBaseModel):
    db_subnet_group_name: str = Field(alias="DBSubnetGroupName")
    """The name for the DB subnet group. This value is stored as a lowercase string. You can't modify the default subnet
    group. Constraints: Must match the name of an existing DBSubnetGroup. Must not be default. Example: mySubnetgroup"""

    db_subnet_group_description: Optional[str] = Field(default=UNSET, alias="DBSubnetGroupDescription")
    """The description for the DB subnet group."""

    subnet_ids: list[str] = Field(alias="SubnetIds")
    """The EC2 subnet IDs for the DB subnet group."""


class ModifyDbSubnetGroupMessageDict(TypedDict):
    db_subnet_group_name: str
    db_subnet_group_description: NotRequired[str]
    subnet_ids: list[str]
