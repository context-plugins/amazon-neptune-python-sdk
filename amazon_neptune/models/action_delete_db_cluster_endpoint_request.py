from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteDbClusterEndpointRequest(SdkBaseModel):
    action: Literal["DeleteDBClusterEndpoint"] = Field(default="DeleteDBClusterEndpoint", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_cluster_endpoint_identifier: str = Field(alias="DBClusterEndpointIdentifier")
    """The identifier associated with the custom endpoint. This parameter is stored as a lowercase string."""


class ActionDeleteDbClusterEndpointRequestDict(TypedDict):
    action: Literal["DeleteDBClusterEndpoint"]
    version: Literal["2014-10-31"]
    db_cluster_endpoint_identifier: str
