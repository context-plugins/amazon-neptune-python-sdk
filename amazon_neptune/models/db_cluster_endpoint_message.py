from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .db_cluster_endpoint import DbClusterEndpoint, DbClusterEndpointDict


class DbClusterEndpointMessage(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous DescribeDBClusterEndpoints request. If this parameter is
    specified, the response includes only records beyond the marker, up to the value specified by MaxRecords."""

    db_cluster_endpoints: Optional[list[DbClusterEndpoint]] = Field(default=UNSET, alias="DBClusterEndpoints")
    """Contains the details of the endpoints associated with the cluster and matching any filter conditions."""


class DbClusterEndpointMessageDict(TypedDict):
    marker: NotRequired[str]
    db_cluster_endpoints: NotRequired[list[DbClusterEndpointDict]]
