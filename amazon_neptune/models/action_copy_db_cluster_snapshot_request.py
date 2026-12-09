from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionCopyDbClusterSnapshotRequest(SdkBaseModel):
    action: Literal["CopyDBClusterSnapshot"] = Field(default="CopyDBClusterSnapshot", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    source_db_cluster_snapshot_identifier: str = Field(alias="SourceDBClusterSnapshotIdentifier")
    """The identifier of the DB cluster snapshot to copy. This parameter is not case-sensitive. If the source DB cluster
    snapshot is in a different region or owned by another account, specify the snapshot ARN. Constraints: Must specify a
    valid system snapshot in the "available" state. Specify a valid DB snapshot identifier. Example:
    my-cluster-snapshot1"""

    target_db_cluster_snapshot_identifier: str = Field(alias="TargetDBClusterSnapshotIdentifier")
    """The identifier of the new DB cluster snapshot to create from the source DB cluster snapshot. This parameter is
    not case-sensitive. Constraints: Must contain from 1 to 63 letters, numbers, or hyphens. First character must be a
    letter. Cannot end with a hyphen or contain two consecutive hyphens. Example: my-cluster-snapshot2"""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The Amazon KMS key ID for an encrypted DB cluster snapshot. The KMS key ID is the Amazon Resource Name (ARN), KMS
    key identifier, or the KMS key alias for the KMS encryption key. If you copy an encrypted DB cluster snapshot from
    your Amazon account, you can specify a value for KmsKeyId to encrypt the copy with a new KMS encryption key. If you
    don't specify a value for KmsKeyId, then the copy of the DB cluster snapshot is encrypted with the same KMS key as
    the source DB cluster snapshot. If you copy an encrypted DB cluster snapshot that is shared from another Amazon
    account, then you must speci"""

    pre_signed_url: Optional[str] = Field(default=UNSET, alias="PreSignedUrl")
    """Not currently supported."""

    copy_tags: Optional[bool] = Field(default=UNSET, alias="CopyTags")
    """True to copy all tags from the source DB cluster snapshot to the target DB cluster snapshot, and otherwise false.
    The default is false."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to assign to the new DB cluster snapshot copy."""


class ActionCopyDbClusterSnapshotRequestDict(TypedDict):
    action: Literal["CopyDBClusterSnapshot"]
    version: Literal["2014-10-31"]
    source_db_cluster_snapshot_identifier: str
    target_db_cluster_snapshot_identifier: str
    kms_key_id: NotRequired[str]
    pre_signed_url: NotRequired[str]
    copy_tags: NotRequired[bool]
    tags: NotRequired[list[TagModelDict]]
