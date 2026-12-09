from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeDbClusterEndpointsRequest(SdkBaseModel):
    action: Literal["DescribeDBClusterEndpoints"] = Field(default="DescribeDBClusterEndpoints", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_cluster_identifier: Optional[str] = Field(default=UNSET, alias="DBClusterIdentifier")
    """The DB cluster identifier of the DB cluster associated with the endpoint. This parameter is stored as a lowercase
    string."""

    db_cluster_endpoint_identifier: Optional[str] = Field(default=UNSET, alias="DBClusterEndpointIdentifier")
    """The identifier of the endpoint to describe. This parameter is stored as a lowercase string."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """A set of name-value pairs that define which endpoints to include in the output. The filters are specified as
    name-value pairs, in the format Name=endpoint_type,Values=endpoint_type1,endpoint_type2,.... Name can be one of:
    db-cluster-endpoint-type, db-cluster-endpoint-custom-type, db-cluster-endpoint-id, db-cluster-endpoint-status.
    Values for the db-cluster-endpoint-type filter can be one or more of: reader, writer, custom. Values for the
    db-cluster-endpoint-custom-type filter can be one or more of: reader, any. Values for the db-cluster-endpoint-status
    filter can be one or more of: available,"""

    max_records: Optional[int] = Field(default=UNSET, alias="MaxRecords")
    """The maximum number of records to include in the response. If more records exist than the specified MaxRecords
    value, a pagination token called a marker is included in the response so you can retrieve the remaining results.
    Default: 100 Constraints: Minimum 20, maximum 100."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous DescribeDBClusterEndpoints request. If this parameter is
    specified, the response includes only records beyond the marker, up to the value specified by MaxRecords."""


class ActionDescribeDbClusterEndpointsRequestDict(TypedDict):
    action: Literal["DescribeDBClusterEndpoints"]
    version: Literal["2014-10-31"]
    db_cluster_identifier: NotRequired[str]
    db_cluster_endpoint_identifier: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
    max_records: NotRequired[int]
    marker: NotRequired[str]
