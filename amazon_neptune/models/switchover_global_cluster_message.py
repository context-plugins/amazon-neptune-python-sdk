from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SwitchoverGlobalClusterMessage(SdkBaseModel):
    global_cluster_identifier: str = Field(alias="GlobalClusterIdentifier")
    """The identifier of the global database cluster to switch over. This parameter isn't case-sensitive. Constraints:
    Must match the identifier of an existing global database cluster."""

    target_db_cluster_identifier: str = Field(alias="TargetDbClusterIdentifier")
    """The Amazon Resource Name (ARN) of the secondary Neptune DB cluster that you want to promote to primary for the
    global database."""


class SwitchoverGlobalClusterMessageDict(TypedDict):
    global_cluster_identifier: str
    target_db_cluster_identifier: str
