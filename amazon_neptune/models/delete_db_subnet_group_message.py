from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDbSubnetGroupMessage(SdkBaseModel):
    db_subnet_group_name: str = Field(alias="DBSubnetGroupName")
    """The name of the database subnet group to delete. You can't delete the default subnet group. Constraints:
    Constraints: Must match the name of an existing DBSubnetGroup. Must not be default. Example: mySubnetgroup"""


class DeleteDbSubnetGroupMessageDict(TypedDict):
    db_subnet_group_name: str
