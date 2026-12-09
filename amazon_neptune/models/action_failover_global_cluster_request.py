from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionFailoverGlobalClusterRequest(SdkBaseModel):
    action: Literal["FailoverGlobalCluster"] = Field(default="FailoverGlobalCluster", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    global_cluster_identifier: str = Field(alias="GlobalClusterIdentifier")
    """Identifier of the Neptune global database that should be failed over. The identifier is the unique key assigned
    by the user when the Neptune global database was created. In other words, it's the name of the global database that
    you want to fail over. Constraints: Must match the identifier of an existing Neptune global database."""

    target_db_cluster_identifier: str = Field(alias="TargetDbClusterIdentifier")
    """The Amazon Resource Name (ARN) of the secondary Neptune DB cluster that you want to promote to primary for the
    global database."""

    allow_data_loss: Optional[bool] = Field(default=UNSET, alias="AllowDataLoss")
    """Specifies whether to allow data loss for this global database cluster operation. Allowing data loss triggers a
    global failover operation. If you don't specify AllowDataLoss, the global database cluster operation defaults to a
    switchover. Constraints: Can't be specified together with the Switchover parameter."""

    switchover: Optional[bool] = Field(default=UNSET, alias="Switchover")
    """Specifies whether to switch over this global database cluster. Constraints: Can't be specified together with the
    AllowDataLoss parameter."""


class ActionFailoverGlobalClusterRequestDict(TypedDict):
    action: Literal["FailoverGlobalCluster"]
    version: Literal["2014-10-31"]
    global_cluster_identifier: str
    target_db_cluster_identifier: str
    allow_data_loss: NotRequired[bool]
    switchover: NotRequired[bool]
