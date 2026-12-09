from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionPromoteReadReplicaDbClusterRequest(SdkBaseModel):
    action: Literal["PromoteReadReplicaDBCluster"] = Field(default="PromoteReadReplicaDBCluster", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_cluster_identifier: str = Field(alias="DBClusterIdentifier")
    """Not supported."""


class ActionPromoteReadReplicaDbClusterRequestDict(TypedDict):
    action: Literal["PromoteReadReplicaDBCluster"]
    version: Literal["2014-10-31"]
    db_cluster_identifier: str
