from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionCreateDbClusterEndpointRequest(SdkBaseModel):
    action: Literal["CreateDBClusterEndpoint"] = Field(default="CreateDBClusterEndpoint", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_cluster_identifier: str = Field(alias="DBClusterIdentifier")
    """The DB cluster identifier of the DB cluster associated with the endpoint. This parameter is stored as a lowercase
    string."""

    db_cluster_endpoint_identifier: str = Field(alias="DBClusterEndpointIdentifier")
    """The identifier to use for the new endpoint. This parameter is stored as a lowercase string."""

    endpoint_type: str = Field(alias="EndpointType")
    """The type of the endpoint. One of: READER, WRITER, ANY."""

    static_members: Optional[list[str]] = Field(default=UNSET, alias="StaticMembers")
    """List of DB instance identifiers that are part of the custom endpoint group."""

    excluded_members: Optional[list[str]] = Field(default=UNSET, alias="ExcludedMembers")
    """List of DB instance identifiers that aren't part of the custom endpoint group. All other eligible instances are
    reachable through the custom endpoint. Only relevant if the list of static members is empty."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to be assigned to the Amazon Neptune resource."""


class ActionCreateDbClusterEndpointRequestDict(TypedDict):
    action: Literal["CreateDBClusterEndpoint"]
    version: Literal["2014-10-31"]
    db_cluster_identifier: str
    db_cluster_endpoint_identifier: str
    endpoint_type: str
    static_members: NotRequired[list[str]]
    excluded_members: NotRequired[list[str]]
    tags: NotRequired[list[TagModelDict]]
