from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PromoteReadReplicaDbClusterMessage(SdkBaseModel):
    db_cluster_identifier: str = Field(alias="DBClusterIdentifier")
    """Not supported."""


class PromoteReadReplicaDbClusterMessageDict(TypedDict):
    db_cluster_identifier: str
