from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDescribeDbClusterSnapshotAttributesRequest(SdkBaseModel):
    action: Literal["DescribeDBClusterSnapshotAttributes"] = Field(
        default="DescribeDBClusterSnapshotAttributes", alias="Action"
    )
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_cluster_snapshot_identifier: str = Field(alias="DBClusterSnapshotIdentifier")
    """The identifier for the DB cluster snapshot to describe the attributes for."""


class ActionDescribeDbClusterSnapshotAttributesRequestDict(TypedDict):
    action: Literal["DescribeDBClusterSnapshotAttributes"]
    version: Literal["2014-10-31"]
    db_cluster_snapshot_identifier: str
