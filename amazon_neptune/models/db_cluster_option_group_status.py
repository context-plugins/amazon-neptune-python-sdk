from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbClusterOptionGroupStatus(SdkBaseModel):
    db_cluster_option_group_name: Optional[str] = Field(default=UNSET, alias="DBClusterOptionGroupName")
    """Not supported by Neptune."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """Not supported by Neptune."""


class DbClusterOptionGroupStatusDict(TypedDict):
    db_cluster_option_group_name: NotRequired[str]
    status: NotRequired[str]
