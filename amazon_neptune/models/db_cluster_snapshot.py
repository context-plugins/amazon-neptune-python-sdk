from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DbClusterSnapshot(SdkBaseModel):
    availability_zones: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZones")
    """Provides the list of EC2 Availability Zones that instances in the DB cluster snapshot can be restored in."""

    db_cluster_snapshot_identifier: Optional[str] = Field(default=UNSET, alias="DBClusterSnapshotIdentifier")
    """Specifies the identifier for a DB cluster snapshot. Must match the identifier of an existing snapshot. After you
    restore a DB cluster using a DBClusterSnapshotIdentifier, you must specify the same DBClusterSnapshotIdentifier for
    any future updates to the DB cluster. When you specify this property for an update, the DB cluster is not restored
    from the snapshot again, and the data in the database is not changed. However, if you don't specify the
    DBClusterSnapshotIdentifier, an empty DB cluster is created, and the original DB cluster is deleted. If you specify
    a property that is different from th"""

    db_cluster_identifier: Optional[str] = Field(default=UNSET, alias="DBClusterIdentifier")
    """Specifies the DB cluster identifier of the DB cluster that this DB cluster snapshot was created from."""

    snapshot_create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="SnapshotCreateTime")
    """Provides the time when the snapshot was taken, in Universal Coordinated Time (UTC)."""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """Specifies the name of the database engine."""

    allocated_storage: Optional[int] = Field(default=UNSET, alias="AllocatedStorage")
    """Specifies the allocated storage size in gibibytes (GiB)."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """Specifies the status of this DB cluster snapshot."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """Specifies the port that the DB cluster was listening on at the time of the snapshot."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """Provides the VPC ID associated with the DB cluster snapshot."""

    cluster_create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ClusterCreateTime")
    """Specifies the time when the DB cluster was created, in Universal Coordinated Time (UTC)."""

    master_username: Optional[str] = Field(default=UNSET, alias="MasterUsername")
    """Not supported by Neptune."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """Provides the version of the database engine for this DB cluster snapshot."""

    license_model: Optional[str] = Field(default=UNSET, alias="LicenseModel")
    """Provides the license model information for this DB cluster snapshot."""

    snapshot_type: Optional[str] = Field(default=UNSET, alias="SnapshotType")
    """Provides the type of the DB cluster snapshot."""

    percent_progress: Optional[int] = Field(default=UNSET, alias="PercentProgress")
    """Specifies the percentage of the estimated data that has been transferred."""

    storage_encrypted: Optional[bool] = Field(default=UNSET, alias="StorageEncrypted")
    """Specifies whether the DB cluster snapshot is encrypted."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """If StorageEncrypted is true, the Amazon KMS key identifier for the encrypted DB cluster snapshot."""

    db_cluster_snapshot_arn: Optional[str] = Field(default=UNSET, alias="DBClusterSnapshotArn")
    """The Amazon Resource Name (ARN) for the DB cluster snapshot."""

    source_db_cluster_snapshot_arn: Optional[str] = Field(default=UNSET, alias="SourceDBClusterSnapshotArn")
    """If the DB cluster snapshot was copied from a source DB cluster snapshot, the Amazon Resource Name (ARN) for the
    source DB cluster snapshot, otherwise, a null value."""

    iam_database_authentication_enabled: Optional[bool] = Field(default=UNSET, alias="IAMDatabaseAuthenticationEnabled")
    """True if mapping of Amazon Identity and Access Management (IAM) accounts to database accounts is enabled, and
    otherwise false."""

    storage_type: Optional[str] = Field(default=UNSET, alias="StorageType")
    """The storage type associated with the DB cluster snapshot."""


class DbClusterSnapshotDict(TypedDict):
    availability_zones: NotRequired[list[str]]
    db_cluster_snapshot_identifier: NotRequired[str]
    db_cluster_identifier: NotRequired[str]
    snapshot_create_time: NotRequired[RFC3339DateTime]
    engine: NotRequired[str]
    allocated_storage: NotRequired[int]
    status: NotRequired[str]
    port: NotRequired[int]
    vpc_id: NotRequired[str]
    cluster_create_time: NotRequired[RFC3339DateTime]
    master_username: NotRequired[str]
    engine_version: NotRequired[str]
    license_model: NotRequired[str]
    snapshot_type: NotRequired[str]
    percent_progress: NotRequired[int]
    storage_encrypted: NotRequired[bool]
    kms_key_id: NotRequired[str]
    db_cluster_snapshot_arn: NotRequired[str]
    source_db_cluster_snapshot_arn: NotRequired[str]
    iam_database_authentication_enabled: NotRequired[bool]
    storage_type: NotRequired[str]
