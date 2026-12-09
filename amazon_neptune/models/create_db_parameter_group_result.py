from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .db_parameter_group import DbParameterGroup, DbParameterGroupDict


class CreateDbParameterGroupResult(SdkBaseModel):
    db_parameter_group: Optional[DbParameterGroup] = Field(default=UNSET, alias="DBParameterGroup")


class CreateDbParameterGroupResultDict(TypedDict):
    db_parameter_group: NotRequired[DbParameterGroupDict]
