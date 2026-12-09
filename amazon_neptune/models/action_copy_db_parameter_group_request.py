from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionCopyDbParameterGroupRequest(SdkBaseModel):
    action: Literal["CopyDBParameterGroup"] = Field(default="CopyDBParameterGroup", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    source_db_parameter_group_identifier: str = Field(alias="SourceDBParameterGroupIdentifier")
    """The identifier or ARN for the source DB parameter group. For information about creating an ARN, see Constructing
    an Amazon Resource Name (ARN). Constraints: Must specify a valid DB parameter group. Must specify a valid DB
    parameter group identifier, for example my-db-param-group, or a valid ARN. The source DB parameter group must be in
    the same Amazon Region as the copy. Neptune does not support cross-Region copying of parameter groups."""

    target_db_parameter_group_identifier: str = Field(alias="TargetDBParameterGroupIdentifier")
    """The identifier for the copied DB parameter group. Constraints: Cannot be null, empty, or blank. Must contain from
    1 to 255 letters, numbers, or hyphens. First character must be a letter. Cannot end with a hyphen or contain two
    consecutive hyphens. Example: my-db-parameter-group"""

    target_db_parameter_group_description: str = Field(alias="TargetDBParameterGroupDescription")
    """A description for the copied DB parameter group."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to be assigned to the copied DB parameter group."""


class ActionCopyDbParameterGroupRequestDict(TypedDict):
    action: Literal["CopyDBParameterGroup"]
    version: Literal["2014-10-31"]
    source_db_parameter_group_identifier: str
    target_db_parameter_group_identifier: str
    target_db_parameter_group_description: str
    tags: NotRequired[list[TagModelDict]]
