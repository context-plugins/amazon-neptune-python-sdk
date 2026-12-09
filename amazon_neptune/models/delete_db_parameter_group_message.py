from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDbParameterGroupMessage(SdkBaseModel):
    db_parameter_group_name: str = Field(alias="DBParameterGroupName")
    """The name of the DB parameter group. Constraints: Must be the name of an existing DB parameter group You can't
    delete a default DB parameter group Cannot be associated with any DB instances"""


class DeleteDbParameterGroupMessageDict(TypedDict):
    db_parameter_group_name: str
