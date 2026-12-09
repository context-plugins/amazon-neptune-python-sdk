from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeDbClusterParametersRequest(SdkBaseModel):
    action: Literal["DescribeDBClusterParameters"] = Field(default="DescribeDBClusterParameters", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_cluster_parameter_group_name: str = Field(alias="DBClusterParameterGroupName")
    """The name of a specific DB cluster parameter group to return parameter details for. Constraints: If supplied, must
    match the name of an existing DBClusterParameterGroup."""

    source: Optional[str] = Field(default=UNSET, alias="Source")
    """A value that indicates to return only parameters for a specific source. Parameter sources can be engine, service,
    or customer."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """This parameter is not currently supported."""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, a pagination token called a marker is included in the response so that the remaining results can be
    retrieved. Default: 100 Constraints: Minimum 20, maximum 100."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous DescribeDBClusterParameters request. If this parameter is
    specified, the response includes only records beyond the marker, up to the value specified by MaxRecords."""


class ActionDescribeDbClusterParametersRequestDict(TypedDict):
    action: Literal["DescribeDBClusterParameters"]
    version: Literal["2014-10-31"]
    db_cluster_parameter_group_name: str
    source: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
    max_records: NotRequired[int]
    marker: NotRequired[str]
