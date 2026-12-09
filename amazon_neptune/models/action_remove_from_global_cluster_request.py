from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionRemoveFromGlobalClusterRequest(SdkBaseModel):
    action: Literal["RemoveFromGlobalCluster"] = Field(default="RemoveFromGlobalCluster", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    global_cluster_identifier: str = Field(alias="GlobalClusterIdentifier")
    """The identifier of the Neptune global database from which to detach the specified Neptune DB cluster."""

    db_cluster_identifier: str = Field(alias="DbClusterIdentifier")
    """The Amazon Resource Name (ARN) identifying the cluster to be detached from the Neptune global database
    cluster."""


class ActionRemoveFromGlobalClusterRequestDict(TypedDict):
    action: Literal["RemoveFromGlobalCluster"]
    version: Literal["2014-10-31"]
    global_cluster_identifier: str
    db_cluster_identifier: str
