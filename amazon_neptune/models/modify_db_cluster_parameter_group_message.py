from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .parameter import Parameter, ParameterDict


class ModifyDbClusterParameterGroupMessage(SdkBaseModel):
    db_cluster_parameter_group_name: str = Field(alias="DBClusterParameterGroupName")
    """The name of the DB cluster parameter group to modify."""

    parameters: list[Parameter] = Field(alias="Parameters")
    """A list of parameters in the DB cluster parameter group to modify."""


class ModifyDbClusterParameterGroupMessageDict(TypedDict):
    db_cluster_parameter_group_name: str
    parameters: list[ParameterDict]
