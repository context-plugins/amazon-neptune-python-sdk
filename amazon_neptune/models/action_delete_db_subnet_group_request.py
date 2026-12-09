from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteDbSubnetGroupRequest(SdkBaseModel):
    action: Literal["DeleteDBSubnetGroup"] = Field(default="DeleteDBSubnetGroup", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_subnet_group_name: str = Field(alias="DBSubnetGroupName")
    """The name of the database subnet group to delete. You can't delete the default subnet group. Constraints:
    Constraints: Must match the name of an existing DBSubnetGroup. Must not be default. Example: mySubnetgroup"""


class ActionDeleteDbSubnetGroupRequestDict(TypedDict):
    action: Literal["DeleteDBSubnetGroup"]
    version: Literal["2014-10-31"]
    db_subnet_group_name: str
