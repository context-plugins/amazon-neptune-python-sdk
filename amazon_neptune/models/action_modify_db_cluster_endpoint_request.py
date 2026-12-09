from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionModifyDbClusterEndpointRequest(SdkBaseModel):
    action: Literal["ModifyDBClusterEndpoint"] = Field(default="ModifyDBClusterEndpoint", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_cluster_endpoint_identifier: str = Field(alias="DBClusterEndpointIdentifier")
    """The identifier of the endpoint to modify. This parameter is stored as a lowercase string."""

    endpoint_type: Optional[str] = Field(default=UNSET, alias="EndpointType")
    """The type of the endpoint. One of: READER, WRITER, ANY."""

    static_members: Optional[list[str]] = Field(default=UNSET, alias="StaticMembers")
    """List of DB instance identifiers that are part of the custom endpoint group."""

    excluded_members: Optional[list[str]] = Field(default=UNSET, alias="ExcludedMembers")
    """List of DB instance identifiers that aren't part of the custom endpoint group. All other eligible instances are
    reachable through the custom endpoint. Only relevant if the list of static members is empty."""


class ActionModifyDbClusterEndpointRequestDict(TypedDict):
    action: Literal["ModifyDBClusterEndpoint"]
    version: Literal["2014-10-31"]
    db_cluster_endpoint_identifier: str
    endpoint_type: NotRequired[str]
    static_members: NotRequired[list[str]]
    excluded_members: NotRequired[list[str]]
