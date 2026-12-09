from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .parameter import Parameter, ParameterDict


class ActionModifyDbClusterParameterGroupRequest(SdkBaseModel):
    action: Literal["ModifyDBClusterParameterGroup"] = Field(default="ModifyDBClusterParameterGroup", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_cluster_parameter_group_name: str = Field(alias="DBClusterParameterGroupName")
    """The name of the DB cluster parameter group to modify."""

    parameters: list[Parameter] = Field(alias="Parameters")
    """A list of parameters in the DB cluster parameter group to modify."""


class ActionModifyDbClusterParameterGroupRequestDict(TypedDict):
    action: Literal["ModifyDBClusterParameterGroup"]
    version: Literal["2014-10-31"]
    db_cluster_parameter_group_name: str
    parameters: list[ParameterDict]
