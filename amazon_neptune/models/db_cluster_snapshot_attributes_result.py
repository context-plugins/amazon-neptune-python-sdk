from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .db_cluster_snapshot_attribute import DbClusterSnapshotAttribute, DbClusterSnapshotAttributeDict


class DbClusterSnapshotAttributesResult(SdkBaseModel):
    db_cluster_snapshot_identifier: Optional[str] = Field(default=UNSET, alias="DBClusterSnapshotIdentifier")
    """The identifier of the manual DB cluster snapshot that the attributes apply to."""

    db_cluster_snapshot_attributes: Optional[list[DbClusterSnapshotAttribute]] = Field(
        default=UNSET, alias="DBClusterSnapshotAttributes"
    )
    """The list of attributes and values for the manual DB cluster snapshot."""


class DbClusterSnapshotAttributesResultDict(TypedDict):
    db_cluster_snapshot_identifier: NotRequired[str]
    db_cluster_snapshot_attributes: NotRequired[list[DbClusterSnapshotAttributeDict]]
