from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteDbClusterParameterGroupRequest(SdkBaseModel):
    action: Literal["DeleteDBClusterParameterGroup"] = Field(default="DeleteDBClusterParameterGroup", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_cluster_parameter_group_name: str = Field(alias="DBClusterParameterGroupName")
    """The name of the DB cluster parameter group. Constraints: Must be the name of an existing DB cluster parameter
    group. You can't delete a default DB cluster parameter group. Cannot be associated with any DB clusters."""


class ActionDeleteDbClusterParameterGroupRequestDict(TypedDict):
    action: Literal["DeleteDBClusterParameterGroup"]
    version: Literal["2014-10-31"]
    db_cluster_parameter_group_name: str
