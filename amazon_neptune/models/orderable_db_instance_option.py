from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .availability_zone import AvailabilityZone, AvailabilityZoneDict


class OrderableDbInstanceOption(SdkBaseModel):
    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The engine type of a DB instance."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The engine version of a DB instance."""

    db_instance_class: Optional[str] = Field(default=UNSET, alias="DBInstanceClass")
    """The DB instance class for a DB instance."""

    license_model: Optional[str] = Field(default=UNSET, alias="LicenseModel")
    """The license model for a DB instance."""

    availability_zones: Optional[list[AvailabilityZone]] = Field(default=UNSET, alias="AvailabilityZones")
    """A list of Availability Zones for a DB instance."""

    multi_az_capable: Optional[bool] = Field(default=UNSET, alias="MultiAZCapable")
    """Indicates whether a DB instance is Multi-AZ capable."""

    read_replica_capable: Optional[bool] = Field(default=UNSET, alias="ReadReplicaCapable")
    """Indicates whether a DB instance can have a Read Replica."""

    vpc: Optional[bool] = Field(default=UNSET, alias="Vpc")
    """Indicates whether a DB instance is in a VPC."""

    supports_storage_encryption: Optional[bool] = Field(default=UNSET, alias="SupportsStorageEncryption")
    """Indicates whether a DB instance supports encrypted storage."""

    storage_type: Optional[str] = Field(default=UNSET, alias="StorageType")
    """Not applicable. In Neptune the storage type is managed at the DB Cluster level."""

    supports_iops: Optional[bool] = Field(default=UNSET, alias="SupportsIops")
    """Indicates whether a DB instance supports provisioned IOPS."""

    supports_enhanced_monitoring: Optional[bool] = Field(default=UNSET, alias="SupportsEnhancedMonitoring")
    """Indicates whether a DB instance supports Enhanced Monitoring at intervals from 1 to 60 seconds."""

    supports_iam_database_authentication: Optional[bool] = Field(
        default=UNSET, alias="SupportsIAMDatabaseAuthentication"
    )
    """Indicates whether a DB instance supports IAM database authentication."""

    supports_performance_insights: Optional[bool] = Field(default=UNSET, alias="SupportsPerformanceInsights")
    """(Not supported by Neptune)"""

    min_storage_size: Optional[int] = Field(default=UNSET, alias="MinStorageSize")
    """Minimum storage size for a DB instance."""

    max_storage_size: Optional[int] = Field(default=UNSET, alias="MaxStorageSize")
    """Maximum storage size for a DB instance."""

    min_iops_per_db_instance: Optional[int] = Field(default=UNSET, alias="MinIopsPerDbInstance")
    """Minimum total provisioned IOPS for a DB instance."""

    max_iops_per_db_instance: Optional[int] = Field(default=UNSET, alias="MaxIopsPerDbInstance")
    """Maximum total provisioned IOPS for a DB instance."""

    min_iops_per_gib: Optional[float] = Field(default=UNSET, alias="MinIopsPerGib")
    """Minimum provisioned IOPS per GiB for a DB instance."""

    max_iops_per_gib: Optional[float] = Field(default=UNSET, alias="MaxIopsPerGib")
    """Maximum provisioned IOPS per GiB for a DB instance."""

    supports_global_databases: Optional[bool] = Field(default=UNSET, alias="SupportsGlobalDatabases")
    """A value that indicates whether you can use Neptune global databases with a specific combination of other DB
    engine attributes."""

    supported_network_types: Optional[list[str]] = Field(default=UNSET, alias="SupportedNetworkTypes")
    """The network types supported by the orderable DB instance option."""


class OrderableDbInstanceOptionDict(TypedDict):
    engine: NotRequired[str]
    engine_version: NotRequired[str]
    db_instance_class: NotRequired[str]
    license_model: NotRequired[str]
    availability_zones: NotRequired[list[AvailabilityZoneDict]]
    multi_az_capable: NotRequired[bool]
    read_replica_capable: NotRequired[bool]
    vpc: NotRequired[bool]
    supports_storage_encryption: NotRequired[bool]
    storage_type: NotRequired[str]
    supports_iops: NotRequired[bool]
    supports_enhanced_monitoring: NotRequired[bool]
    supports_iam_database_authentication: NotRequired[bool]
    supports_performance_insights: NotRequired[bool]
    min_storage_size: NotRequired[int]
    max_storage_size: NotRequired[int]
    min_iops_per_db_instance: NotRequired[int]
    max_iops_per_db_instance: NotRequired[int]
    min_iops_per_gib: NotRequired[float]
    max_iops_per_gib: NotRequired[float]
    supports_global_databases: NotRequired[bool]
    supported_network_types: NotRequired[list[str]]
