from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionSwitchoverGlobalClusterRequest(SdkBaseModel):
    action: Literal["SwitchoverGlobalCluster"] = Field(default="SwitchoverGlobalCluster", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    global_cluster_identifier: str = Field(alias="GlobalClusterIdentifier")
    """The identifier of the global database cluster to switch over. This parameter isn't case-sensitive. Constraints:
    Must match the identifier of an existing global database cluster."""

    target_db_cluster_identifier: str = Field(alias="TargetDbClusterIdentifier")
    """The Amazon Resource Name (ARN) of the secondary Neptune DB cluster that you want to promote to primary for the
    global database."""


class ActionSwitchoverGlobalClusterRequestDict(TypedDict):
    action: Literal["SwitchoverGlobalCluster"]
    version: Literal["2014-10-31"]
    global_cluster_identifier: str
    target_db_cluster_identifier: str
