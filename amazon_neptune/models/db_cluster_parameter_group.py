from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbClusterParameterGroup(SdkBaseModel):
    db_cluster_parameter_group_name: Optional[str] = Field(default=UNSET, alias="DBClusterParameterGroupName")
    """Provides the name of the DB cluster parameter group."""

    db_parameter_group_family: Optional[str] = Field(default=UNSET, alias="DBParameterGroupFamily")
    """Provides the name of the DB parameter group family that this DB cluster parameter group is compatible with."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Provides the customer-specified description for this DB cluster parameter group."""

    db_cluster_parameter_group_arn: Optional[str] = Field(default=UNSET, alias="DBClusterParameterGroupArn")
    """The Amazon Resource Name (ARN) for the DB cluster parameter group."""


class DbClusterParameterGroupDict(TypedDict):
    db_cluster_parameter_group_name: NotRequired[str]
    db_parameter_group_family: NotRequired[str]
    description: NotRequired[str]
    db_cluster_parameter_group_arn: NotRequired[str]
