from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .parameter import Parameter, ParameterDict


class ActionModifyDbParameterGroupRequest(SdkBaseModel):
    action: Literal["ModifyDBParameterGroup"] = Field(default="ModifyDBParameterGroup", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_parameter_group_name: str = Field(alias="DBParameterGroupName")
    """The name of the DB parameter group. Constraints: If supplied, must match the name of an existing
    DBParameterGroup."""

    parameters: list[Parameter] = Field(alias="Parameters")
    """An array of parameter names, values, and the apply method for the parameter update. At least one parameter name,
    value, and apply method must be supplied; subsequent arguments are optional. A maximum of 20 parameters can be
    modified in a single request. Valid Values (for the application method): immediate | pending-reboot You can use the
    immediate value with dynamic parameters only. You can use the pending-reboot value for both dynamic and static
    parameters, and changes are applied when you reboot the DB instance without failover."""


class ActionModifyDbParameterGroupRequestDict(TypedDict):
    action: Literal["ModifyDBParameterGroup"]
    version: Literal["2014-10-31"]
    db_parameter_group_name: str
    parameters: list[ParameterDict]
