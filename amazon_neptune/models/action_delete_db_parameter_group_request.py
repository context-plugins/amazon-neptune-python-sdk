from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteDbParameterGroupRequest(SdkBaseModel):
    action: Literal["DeleteDBParameterGroup"] = Field(default="DeleteDBParameterGroup", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_parameter_group_name: str = Field(alias="DBParameterGroupName")
    """The name of the DB parameter group. Constraints: Must be the name of an existing DB parameter group You can't
    delete a default DB parameter group Cannot be associated with any DB instances"""


class ActionDeleteDbParameterGroupRequestDict(TypedDict):
    action: Literal["DeleteDBParameterGroup"]
    version: Literal["2014-10-31"]
    db_parameter_group_name: str
