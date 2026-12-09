from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .db_cluster_parameter_group import DbClusterParameterGroup, DbClusterParameterGroupDict


class DbClusterParameterGroupsMessage(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous DescribeDBClusterParameterGroups request. If this parameter
    is specified, the response includes only records beyond the marker, up to the value specified by MaxRecords."""

    db_cluster_parameter_groups: Optional[list[DbClusterParameterGroup]] = Field(
        default=UNSET, alias="DBClusterParameterGroups"
    )
    """A list of DB cluster parameter groups."""


class DbClusterParameterGroupsMessageDict(TypedDict):
    marker: NotRequired[str]
    db_cluster_parameter_groups: NotRequired[list[DbClusterParameterGroupDict]]
