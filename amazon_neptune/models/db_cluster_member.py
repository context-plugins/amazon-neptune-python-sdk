from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbClusterMember(SdkBaseModel):
    db_instance_identifier: Optional[str] = Field(default=UNSET, alias="DBInstanceIdentifier")
    """Specifies the instance identifier for this member of the DB cluster."""

    is_cluster_writer: Optional[bool] = Field(default=UNSET, alias="IsClusterWriter")
    """Value that is true if the cluster member is the primary instance for the DB cluster and false otherwise."""

    db_cluster_parameter_group_status: Optional[str] = Field(default=UNSET, alias="DBClusterParameterGroupStatus")
    """Specifies the status of the DB cluster parameter group for this member of the DB cluster."""

    promotion_tier: Optional[int] = Field(default=UNSET, alias="PromotionTier")
    """A value that specifies the order in which a Read Replica is promoted to the primary instance after a failure of
    the existing primary instance."""


class DbClusterMemberDict(TypedDict):
    db_instance_identifier: NotRequired[str]
    is_cluster_writer: NotRequired[bool]
    db_cluster_parameter_group_status: NotRequired[str]
    promotion_tier: NotRequired[int]
