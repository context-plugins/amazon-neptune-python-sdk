from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .parameter import Parameter, ParameterDict


class DbClusterParameterGroupDetails(SdkBaseModel):
    parameters: Optional[list[Parameter]] = Field(default=UNSET, alias="Parameters")
    """Provides a list of parameters for the DB cluster parameter group."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous DescribeDBClusterParameters request. If this parameter is
    specified, the response includes only records beyond the marker, up to the value specified by MaxRecords ."""


class DbClusterParameterGroupDetailsDict(TypedDict):
    parameters: NotRequired[list[ParameterDict]]
    marker: NotRequired[str]
