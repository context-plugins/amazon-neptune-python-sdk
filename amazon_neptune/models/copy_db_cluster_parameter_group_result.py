from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .db_cluster_parameter_group import DbClusterParameterGroup, DbClusterParameterGroupDict


class CopyDbClusterParameterGroupResult(SdkBaseModel):
    db_cluster_parameter_group: Optional[DbClusterParameterGroup] = Field(
        default=UNSET, alias="DBClusterParameterGroup"
    )


class CopyDbClusterParameterGroupResultDict(TypedDict):
    db_cluster_parameter_group: NotRequired[DbClusterParameterGroupDict]
