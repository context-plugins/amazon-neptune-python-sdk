from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyDbClusterEndpointOutput(SdkBaseModel):
    db_cluster_endpoint_identifier: Optional[str] = Field(default=UNSET, alias="DBClusterEndpointIdentifier")
    """The identifier associated with the endpoint. This parameter is stored as a lowercase string."""

    db_cluster_identifier: Optional[str] = Field(default=UNSET, alias="DBClusterIdentifier")
    """The DB cluster identifier of the DB cluster associated with the endpoint. This parameter is stored as a lowercase
    string."""

    db_cluster_endpoint_resource_identifier: Optional[str] = Field(
        default=UNSET, alias="DBClusterEndpointResourceIdentifier"
    )
    """A unique system-generated identifier for an endpoint. It remains the same for the whole life of the endpoint."""

    endpoint: Optional[str] = Field(default=UNSET, alias="Endpoint")
    """The DNS address of the endpoint."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """The current status of the endpoint. One of: creating, available, deleting, inactive, modifying. The inactive
    state applies to an endpoint that cannot be used for a certain kind of cluster, such as a writer endpoint for a
    read-only secondary cluster in a global database."""

    endpoint_type: Optional[str] = Field(default=UNSET, alias="EndpointType")
    """The type of the endpoint. One of: READER, WRITER, CUSTOM."""

    custom_endpoint_type: Optional[str] = Field(default=UNSET, alias="CustomEndpointType")
    """The type associated with a custom endpoint. One of: READER, WRITER, ANY."""

    static_members: Optional[list[str]] = Field(default=UNSET, alias="StaticMembers")
    """List of DB instance identifiers that are part of the custom endpoint group."""

    excluded_members: Optional[list[str]] = Field(default=UNSET, alias="ExcludedMembers")
    """List of DB instance identifiers that aren't part of the custom endpoint group. All other eligible instances are
    reachable through the custom endpoint. Only relevant if the list of static members is empty."""

    db_cluster_endpoint_arn: Optional[str] = Field(default=UNSET, alias="DBClusterEndpointArn")
    """The Amazon Resource Name (ARN) for the endpoint."""


class ModifyDbClusterEndpointOutputDict(TypedDict):
    db_cluster_endpoint_identifier: NotRequired[str]
    db_cluster_identifier: NotRequired[str]
    db_cluster_endpoint_resource_identifier: NotRequired[str]
    endpoint: NotRequired[str]
    status: NotRequired[str]
    endpoint_type: NotRequired[str]
    custom_endpoint_type: NotRequired[str]
    static_members: NotRequired[list[str]]
    excluded_members: NotRequired[list[str]]
    db_cluster_endpoint_arn: NotRequired[str]
