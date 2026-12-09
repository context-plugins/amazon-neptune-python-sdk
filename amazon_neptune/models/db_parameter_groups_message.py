from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .db_parameter_group import DbParameterGroup, DbParameterGroupDict


class DbParameterGroupsMessage(SdkBaseModel):
    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """An optional pagination token provided by a previous request. If this parameter is specified, the response
    includes only records beyond the marker, up to the value specified by MaxRecords."""

    db_parameter_groups: Optional[list[DbParameterGroup]] = Field(default=UNSET, alias="DBParameterGroups")
    """A list of DBParameterGroup instances."""


class DbParameterGroupsMessageDict(TypedDict):
    marker: NotRequired[str]
    db_parameter_groups: NotRequired[list[DbParameterGroupDict]]
