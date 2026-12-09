from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionCopyDbClusterParameterGroupRequest(SdkBaseModel):
    action: Literal["CopyDBClusterParameterGroup"] = Field(default="CopyDBClusterParameterGroup", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    source_db_cluster_parameter_group_identifier: str = Field(alias="SourceDBClusterParameterGroupIdentifier")
    """The identifier or Amazon Resource Name (ARN) for the source DB cluster parameter group. For information about
    creating an ARN, see Constructing an Amazon Resource Name (ARN). Constraints: Must specify a valid DB cluster
    parameter group. Must specify a valid DB cluster parameter group identifier, for example my-db-cluster-param-group,
    or a valid ARN. The source DB cluster parameter group must be in the same Amazon Region as the copy. Neptune does
    not support cross-Region copying of parameter groups."""

    target_db_cluster_parameter_group_identifier: str = Field(alias="TargetDBClusterParameterGroupIdentifier")
    """The identifier for the copied DB cluster parameter group. Constraints: Cannot be null, empty, or blank Must
    contain from 1 to 255 letters, numbers, or hyphens First character must be a letter Cannot end with a hyphen or
    contain two consecutive hyphens Example: my-cluster-param-group1"""

    target_db_cluster_parameter_group_description: str = Field(alias="TargetDBClusterParameterGroupDescription")
    """A description for the copied DB cluster parameter group."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to be assigned to the copied DB cluster parameter group."""


class ActionCopyDbClusterParameterGroupRequestDict(TypedDict):
    action: Literal["CopyDBClusterParameterGroup"]
    version: Literal["2014-10-31"]
    source_db_cluster_parameter_group_identifier: str
    target_db_cluster_parameter_group_identifier: str
    target_db_cluster_parameter_group_description: str
    tags: NotRequired[list[TagModelDict]]
