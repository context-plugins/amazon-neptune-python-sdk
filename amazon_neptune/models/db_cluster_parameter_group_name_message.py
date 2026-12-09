from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbClusterParameterGroupNameMessage(SdkBaseModel):
    db_cluster_parameter_group_name: Optional[str] = Field(default=UNSET, alias="DBClusterParameterGroupName")
    """The name of the DB cluster parameter group. Constraints: Must be 1 to 255 letters or numbers. First character
    must be a letter Cannot end with a hyphen or contain two consecutive hyphens This value is stored as a lowercase
    string."""


class DbClusterParameterGroupNameMessageDict(TypedDict):
    db_cluster_parameter_group_name: NotRequired[str]
