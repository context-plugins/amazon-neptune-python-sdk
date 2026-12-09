from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeDbClusterSnapshotAttributesMessage(SdkBaseModel):
    db_cluster_snapshot_identifier: str = Field(alias="DBClusterSnapshotIdentifier")
    """The identifier for the DB cluster snapshot to describe the attributes for."""


class DescribeDbClusterSnapshotAttributesMessageDict(TypedDict):
    db_cluster_snapshot_identifier: str
