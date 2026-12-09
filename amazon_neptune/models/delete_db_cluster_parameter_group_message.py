from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteDbClusterParameterGroupMessage(SdkBaseModel):
    db_cluster_parameter_group_name: str = Field(alias="DBClusterParameterGroupName")
    """The name of the DB cluster parameter group. Constraints: Must be the name of an existing DB cluster parameter
    group. You can't delete a default DB cluster parameter group. Cannot be associated with any DB clusters."""


class DeleteDbClusterParameterGroupMessageDict(TypedDict):
    db_cluster_parameter_group_name: str
