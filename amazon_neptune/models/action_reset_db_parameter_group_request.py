from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .parameter import Parameter, ParameterDict


class ActionResetDbParameterGroupRequest(SdkBaseModel):
    action: Literal["ResetDBParameterGroup"] = Field(default="ResetDBParameterGroup", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_parameter_group_name: str = Field(alias="DBParameterGroupName")
    """The name of the DB parameter group. Constraints: Must match the name of an existing DBParameterGroup."""

    reset_all_parameters: Optional[bool] = Field(default=UNSET, alias="ResetAllParameters")
    """Specifies whether (true) or not (false) to reset all parameters in the DB parameter group to default values.
    Default: true"""

    parameters: Optional[list[Parameter]] = Field(default=UNSET, alias="Parameters")
    """To reset the entire DB parameter group, specify the DBParameterGroup name and ResetAllParameters parameters. To
    reset specific parameters, provide a list of the following: ParameterName and ApplyMethod. A maximum of 20
    parameters can be modified in a single request. Valid Values (for Apply method): pending-reboot"""


class ActionResetDbParameterGroupRequestDict(TypedDict):
    action: Literal["ResetDBParameterGroup"]
    version: Literal["2014-10-31"]
    db_parameter_group_name: str
    reset_all_parameters: NotRequired[bool]
    parameters: NotRequired[list[ParameterDict]]
