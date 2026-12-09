from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateDbClusterParameterGroupMessage(SdkBaseModel):
    db_cluster_parameter_group_name: str = Field(alias="DBClusterParameterGroupName")
    """The name of the DB cluster parameter group. Constraints: Must match the name of an existing
    DBClusterParameterGroup. This value is stored as a lowercase string."""

    db_parameter_group_family: str = Field(alias="DBParameterGroupFamily")
    """The DB cluster parameter group family name. A DB cluster parameter group can be associated with one and only one
    DB cluster parameter group family, and can be applied only to a DB cluster running a database engine and engine
    version compatible with that DB cluster parameter group family."""

    description: str = Field(alias="Description")
    """The description for the DB cluster parameter group."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to be assigned to the new DB cluster parameter group."""


class CreateDbClusterParameterGroupMessageDict(TypedDict):
    db_cluster_parameter_group_name: str
    db_parameter_group_family: str
    description: str
    tags: NotRequired[list[TagModelDict]]
