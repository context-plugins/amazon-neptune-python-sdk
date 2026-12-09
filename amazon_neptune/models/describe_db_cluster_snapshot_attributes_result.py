from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .db_cluster_snapshot_attributes_result import (
    DbClusterSnapshotAttributesResult,
    DbClusterSnapshotAttributesResultDict,
)


class DescribeDbClusterSnapshotAttributesResult(SdkBaseModel):
    db_cluster_snapshot_attributes_result: Optional[DbClusterSnapshotAttributesResult] = Field(
        default=UNSET, alias="DBClusterSnapshotAttributesResult"
    )


class DescribeDbClusterSnapshotAttributesResultDict(TypedDict):
    db_cluster_snapshot_attributes_result: NotRequired[DbClusterSnapshotAttributesResultDict]
