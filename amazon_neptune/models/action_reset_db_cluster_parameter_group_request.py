from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .parameter import Parameter, ParameterDict


class ActionResetDbClusterParameterGroupRequest(SdkBaseModel):
    action: Literal["ResetDBClusterParameterGroup"] = Field(default="ResetDBClusterParameterGroup", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_cluster_parameter_group_name: str = Field(alias="DBClusterParameterGroupName")
    """The name of the DB cluster parameter group to reset."""

    reset_all_parameters: Optional[bool] = Field(default=UNSET, alias="ResetAllParameters")
    """A value that is set to true to reset all parameters in the DB cluster parameter group to their default values,
    and false otherwise. You can't use this parameter if there is a list of parameter names specified for the Parameters
    parameter."""

    parameters: Optional[list[Parameter]] = Field(default=UNSET, alias="Parameters")
    """A list of parameter names in the DB cluster parameter group to reset to the default values. You can't use this
    parameter if the ResetAllParameters parameter is set to true."""


class ActionResetDbClusterParameterGroupRequestDict(TypedDict):
    action: Literal["ResetDBClusterParameterGroup"]
    version: Literal["2014-10-31"]
    db_cluster_parameter_group_name: str
    reset_all_parameters: NotRequired[bool]
    parameters: NotRequired[list[ParameterDict]]
