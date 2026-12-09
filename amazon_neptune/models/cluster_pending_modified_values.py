from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pending_cloudwatch_logs_exports import PendingCloudwatchLogsExports, PendingCloudwatchLogsExportsDict


class ClusterPendingModifiedValues(SdkBaseModel):
    pending_cloudwatch_logs_exports: Optional[PendingCloudwatchLogsExports] = Field(
        default=UNSET, alias="PendingCloudwatchLogsExports"
    )
    db_cluster_identifier: Optional[str] = Field(default=UNSET, alias="DBClusterIdentifier")
    """The DBClusterIdentifier value for the DB cluster."""

    iam_database_authentication_enabled: Optional[bool] = Field(default=UNSET, alias="IAMDatabaseAuthenticationEnabled")
    """A value that indicates whether mapping of Amazon Web Services Identity and Access Management (IAM) accounts to
    database accounts is enabled."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The database engine version."""

    backup_retention_period: Optional[int] = Field(default=UNSET, alias="BackupRetentionPeriod")
    """The number of days for which automatic DB snapshots are retained."""

    storage_type: Optional[str] = Field(default=UNSET, alias="StorageType")
    """The pending change in storage type for the DB cluster. Valid Values: standard – ( the default ) Configures
    cost-effective database storage for applications with moderate to small I/O usage. iopt1 – Enables I/O-Optimized
    storage that's designed to meet the needs of I/O-intensive graph workloads that require predictable pricing with low
    I/O latency and consistent I/O throughput. Neptune I/O-Optimized storage is only available starting with engine
    release 1.3.0.0."""

    allocated_storage: Optional[int] = Field(default=UNSET, alias="AllocatedStorage")
    """The allocated storage size in gibibytes (GiB) for database engines. For Neptune, AllocatedStorage always returns
    1, because Neptune DB cluster storage size isn't fixed, but instead automatically adjusts as needed."""

    iops: Optional[int] = Field(default=UNSET, alias="Iops")
    """The Provisioned IOPS (I/O operations per second) value. This setting is only for Multi-AZ DB clusters."""

    network_type: Optional[str] = Field(default=UNSET, alias="NetworkType")
    """The pending change in network type for the DB cluster. Valid Values: IPV4, DUAL"""


class ClusterPendingModifiedValuesDict(TypedDict):
    pending_cloudwatch_logs_exports: NotRequired[PendingCloudwatchLogsExportsDict]
    db_cluster_identifier: NotRequired[str]
    iam_database_authentication_enabled: NotRequired[bool]
    engine_version: NotRequired[str]
    backup_retention_period: NotRequired[int]
    storage_type: NotRequired[str]
    allocated_storage: NotRequired[int]
    iops: NotRequired[int]
    network_type: NotRequired[str]
