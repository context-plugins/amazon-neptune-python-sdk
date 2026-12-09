from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbParameterGroupNameMessage(SdkBaseModel):
    db_parameter_group_name: Optional[str] = Field(default=UNSET, alias="DBParameterGroupName")
    """Provides the name of the DB parameter group."""


class DbParameterGroupNameMessageDict(TypedDict):
    db_parameter_group_name: NotRequired[str]
