from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .parameter import Parameter, ParameterDict


class ModifyDbParameterGroupMessage(SdkBaseModel):
    db_parameter_group_name: str = Field(alias="DBParameterGroupName")
    """The name of the DB parameter group. Constraints: If supplied, must match the name of an existing
    DBParameterGroup."""

    parameters: list[Parameter] = Field(alias="Parameters")
    """An array of parameter names, values, and the apply method for the parameter update. At least one parameter name,
    value, and apply method must be supplied; subsequent arguments are optional. A maximum of 20 parameters can be
    modified in a single request. Valid Values (for the application method): immediate | pending-reboot You can use the
    immediate value with dynamic parameters only. You can use the pending-reboot value for both dynamic and static
    parameters, and changes are applied when you reboot the DB instance without failover."""


class ModifyDbParameterGroupMessageDict(TypedDict):
    db_parameter_group_name: str
    parameters: list[ParameterDict]
