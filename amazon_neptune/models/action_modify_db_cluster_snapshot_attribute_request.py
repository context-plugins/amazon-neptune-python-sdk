from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionModifyDbClusterSnapshotAttributeRequest(SdkBaseModel):
    action: Literal["ModifyDBClusterSnapshotAttribute"] = Field(
        default="ModifyDBClusterSnapshotAttribute", alias="Action"
    )
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_cluster_snapshot_identifier: str = Field(alias="DBClusterSnapshotIdentifier")
    """The identifier for the DB cluster snapshot to modify the attributes for."""

    attribute_name: str = Field(alias="AttributeName")
    """The name of the DB cluster snapshot attribute to modify. To manage authorization for other Amazon accounts to
    copy or restore a manual DB cluster snapshot, set this value to restore."""

    values_to_add: Optional[list[str]] = Field(default=UNSET, alias="ValuesToAdd")
    """A list of DB cluster snapshot attributes to add to the attribute specified by AttributeName. To authorize other
    Amazon accounts to copy or restore a manual DB cluster snapshot, set this list to include one or more Amazon account
    IDs, or all to make the manual DB cluster snapshot restorable by any Amazon account. Do not add the all value for
    any manual DB cluster snapshots that contain private information that you don't want available to all Amazon
    accounts."""

    values_to_remove: Optional[list[str]] = Field(default=UNSET, alias="ValuesToRemove")
    """A list of DB cluster snapshot attributes to remove from the attribute specified by AttributeName. To remove
    authorization for other Amazon accounts to copy or restore a manual DB cluster snapshot, set this list to include
    one or more Amazon account identifiers, or all to remove authorization for any Amazon account to copy or restore the
    DB cluster snapshot. If you specify all, an Amazon account whose account ID is explicitly added to the restore
    attribute can still copy or restore a manual DB cluster snapshot."""


class ActionModifyDbClusterSnapshotAttributeRequestDict(TypedDict):
    action: Literal["ModifyDBClusterSnapshotAttribute"]
    version: Literal["2014-10-31"]
    db_cluster_snapshot_identifier: str
    attribute_name: str
    values_to_add: NotRequired[list[str]]
    values_to_remove: NotRequired[list[str]]
