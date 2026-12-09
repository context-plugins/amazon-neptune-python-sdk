from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbParameterGroupStatus(SdkBaseModel):
    db_parameter_group_name: Optional[str] = Field(default=UNSET, alias="DBParameterGroupName")
    """The name of the DB parameter group."""

    parameter_apply_status: Optional[str] = Field(default=UNSET, alias="ParameterApplyStatus")
    """The status of parameter updates."""


class DbParameterGroupStatusDict(TypedDict):
    db_parameter_group_name: NotRequired[str]
    parameter_apply_status: NotRequired[str]
