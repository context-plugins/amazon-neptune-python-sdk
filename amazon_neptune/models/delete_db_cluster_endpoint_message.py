from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDbClusterEndpointMessage(SdkBaseModel):
    db_cluster_endpoint_identifier: str = Field(alias="DBClusterEndpointIdentifier")
    """The identifier associated with the custom endpoint. This parameter is stored as a lowercase string."""


class DeleteDbClusterEndpointMessageDict(TypedDict):
    db_cluster_endpoint_identifier: str
