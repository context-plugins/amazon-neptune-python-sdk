from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyDbClusterEndpointMessage(SdkBaseModel):
    db_cluster_endpoint_identifier: str = Field(alias="DBClusterEndpointIdentifier")
    """The identifier of the endpoint to modify. This parameter is stored as a lowercase string."""

    endpoint_type: Optional[str] = Field(default=UNSET, alias="EndpointType")
    """The type of the endpoint. One of: READER, WRITER, ANY."""

    static_members: Optional[list[str]] = Field(default=UNSET, alias="StaticMembers")
    """List of DB instance identifiers that are part of the custom endpoint group."""

    excluded_members: Optional[list[str]] = Field(default=UNSET, alias="ExcludedMembers")
    """List of DB instance identifiers that aren't part of the custom endpoint group. All other eligible instances are
    reachable through the custom endpoint. Only relevant if the list of static members is empty."""


class ModifyDbClusterEndpointMessageDict(TypedDict):
    db_cluster_endpoint_identifier: str
    endpoint_type: NotRequired[str]
    static_members: NotRequired[list[str]]
    excluded_members: NotRequired[list[str]]
