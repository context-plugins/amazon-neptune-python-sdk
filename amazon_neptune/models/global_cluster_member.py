from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GlobalClusterMember(SdkBaseModel):
    db_cluster_arn: Optional[str] = Field(default=UNSET, alias="DBClusterArn")
    """The Amazon Resource Name (ARN) for each Neptune cluster."""

    readers: Optional[list[str]] = Field(default=UNSET, alias="Readers")
    """The Amazon Resource Name (ARN) for each read-only secondary cluster associated with the Neptune global
    database."""

    is_writer: Optional[bool] = Field(default=UNSET, alias="IsWriter")
    """Specifies whether the Neptune cluster is the primary cluster (that is, has read-write capability) for the Neptune
    global database with which it is associated."""


class GlobalClusterMemberDict(TypedDict):
    db_cluster_arn: NotRequired[str]
    readers: NotRequired[list[str]]
    is_writer: NotRequired[bool]
