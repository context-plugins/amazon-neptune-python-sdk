from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .db_cluster_snapshot import DbClusterSnapshot, DbClusterSnapshotDict


class CopyDbClusterSnapshotResult(SdkBaseModel):
    db_cluster_snapshot: Optional[DbClusterSnapshot] = Field(default=UNSET, alias="DBClusterSnapshot")


class CopyDbClusterSnapshotResultDict(TypedDict):
    db_cluster_snapshot: NotRequired[DbClusterSnapshotDict]
