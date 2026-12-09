from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RemoveFromGlobalClusterMessage(SdkBaseModel):
    global_cluster_identifier: str = Field(alias="GlobalClusterIdentifier")
    """The identifier of the Neptune global database from which to detach the specified Neptune DB cluster."""

    db_cluster_identifier: str = Field(alias="DbClusterIdentifier")
    """The Amazon Resource Name (ARN) identifying the cluster to be detached from the Neptune global database
    cluster."""


class RemoveFromGlobalClusterMessageDict(TypedDict):
    global_cluster_identifier: str
    db_cluster_identifier: str
