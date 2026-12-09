from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .db_cluster_snapshot_attributes_result import (
    DbClusterSnapshotAttributesResult,
    DbClusterSnapshotAttributesResultDict,
)


class ModifyDbClusterSnapshotAttributeResult(SdkBaseModel):
    db_cluster_snapshot_attributes_result: Optional[DbClusterSnapshotAttributesResult] = Field(
        default=UNSET, alias="DBClusterSnapshotAttributesResult"
    )


class ModifyDbClusterSnapshotAttributeResultDict(TypedDict):
    db_cluster_snapshot_attributes_result: NotRequired[DbClusterSnapshotAttributesResultDict]
