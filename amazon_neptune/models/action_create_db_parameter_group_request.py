from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionCreateDbParameterGroupRequest(SdkBaseModel):
    action: Literal["CreateDBParameterGroup"] = Field(default="CreateDBParameterGroup", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_parameter_group_name: str = Field(alias="DBParameterGroupName")
    """The name of the DB parameter group. Constraints: Must be 1 to 255 letters, numbers, or hyphens. First character
    must be a letter Cannot end with a hyphen or contain two consecutive hyphens This value is stored as a lowercase
    string."""

    db_parameter_group_family: str = Field(alias="DBParameterGroupFamily")
    """The DB parameter group family name. A DB parameter group can be associated with one and only one DB parameter
    group family, and can be applied only to a DB instance running a database engine and engine version compatible with
    that DB parameter group family."""

    description: str = Field(alias="Description")
    """The description for the DB parameter group."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to be assigned to the new DB parameter group."""


class ActionCreateDbParameterGroupRequestDict(TypedDict):
    action: Literal["CreateDBParameterGroup"]
    version: Literal["2014-10-31"]
    db_parameter_group_name: str
    db_parameter_group_family: str
    description: str
    tags: NotRequired[list[TagModelDict]]
