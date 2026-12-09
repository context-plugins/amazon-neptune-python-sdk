from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_failover_state import StatusFailoverStateOrStr


class FailoverState(SdkBaseModel):
    status: Optional[StatusFailoverStateOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the global cluster. Possible values are as follows: pending  The service received a
    request to switch over or fail over the global cluster. The global cluster's primary DB cluster and the specified
    secondary DB cluster are being verified before the operation starts. failing-over  Neptune is promoting the chosen
    secondary Neptune DB cluster to become the new primary DB cluster to fail over the global cluster. cancelling  The
    request to switch over or fail over the global cluster was cancelled and the primary Neptune DB cluster and the
    selected secondary Neptune DB clust"""

    from_db_cluster_arn: Optional[str] = Field(default=UNSET, alias="FromDbClusterArn")
    """The Amazon Resource Name (ARN) of the Neptune DB cluster that is currently being demoted, and which is associated
    with this state."""

    to_db_cluster_arn: Optional[str] = Field(default=UNSET, alias="ToDbClusterArn")
    """The Amazon Resource Name (ARN) of the Neptune DB cluster that is currently being promoted, and which is
    associated with this state."""

    is_data_loss_allowed: Optional[bool] = Field(default=UNSET, alias="IsDataLossAllowed")
    """Indicates whether the operation is a global switchover or a global failover. If data loss is allowed, then the
    operation is a global failover. Otherwise, it's a switchover."""


class FailoverStateDict(TypedDict):
    status: NotRequired[StatusFailoverStateOrStr]
    from_db_cluster_arn: NotRequired[str]
    to_db_cluster_arn: NotRequired[str]
    is_data_loss_allowed: NotRequired[bool]
