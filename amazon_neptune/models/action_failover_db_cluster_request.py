from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionFailoverDbClusterRequest(SdkBaseModel):
    action: Literal["FailoverDBCluster"] = Field(default="FailoverDBCluster", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_cluster_identifier: Optional[str] = Field(default=UNSET, alias="DBClusterIdentifier")
    """A DB cluster identifier to force a failover for. This parameter is not case-sensitive. Constraints: Must match
    the identifier of an existing DBCluster."""

    target_db_instance_identifier: Optional[str] = Field(default=UNSET, alias="TargetDBInstanceIdentifier")
    """The name of the instance to promote to the primary instance. You must specify the instance identifier for an Read
    Replica in the DB cluster. For example, mydbcluster-replica1."""


class ActionFailoverDbClusterRequestDict(TypedDict):
    action: Literal["FailoverDBCluster"]
    version: Literal["2014-10-31"]
    db_cluster_identifier: NotRequired[str]
    target_db_instance_identifier: NotRequired[str]
