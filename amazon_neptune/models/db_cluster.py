from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .cluster_pending_modified_values import ClusterPendingModifiedValues, ClusterPendingModifiedValuesDict
from .db_cluster_member import DbClusterMember, DbClusterMemberDict
from .db_cluster_option_group_status import DbClusterOptionGroupStatus, DbClusterOptionGroupStatusDict
from .db_cluster_role import DbClusterRole, DbClusterRoleDict
from .serverless_v2_scaling_configuration_info import (
    ServerlessV2ScalingConfigurationInfo,
    ServerlessV2ScalingConfigurationInfoDict,
)
from .vpc_security_group_membership import VpcSecurityGroupMembership, VpcSecurityGroupMembershipDict


class DbCluster(SdkBaseModel):
    allocated_storage: Optional[int] = Field(default=UNSET, alias="AllocatedStorage")
    """AllocatedStorage always returns 1, because Neptune DB cluster storage size is not fixed, but instead
    automatically adjusts as needed."""

    availability_zones: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZones")
    """Provides the list of EC2 Availability Zones that instances in the DB cluster can be created in."""

    backup_retention_period: Optional[int] = Field(default=UNSET, alias="BackupRetentionPeriod")
    """Specifies the number of days for which automatic DB snapshots are retained."""

    character_set_name: Optional[str] = Field(default=UNSET, alias="CharacterSetName")
    """Not supported by Neptune."""

    database_name: Optional[str] = Field(default=UNSET, alias="DatabaseName")
    """Contains the name of the initial database of this DB cluster that was provided at create time, if one was
    specified when the DB cluster was created. This same name is returned for the life of the DB cluster."""

    db_cluster_identifier: Optional[str] = Field(default=UNSET, alias="DBClusterIdentifier")
    """Contains a user-supplied DB cluster identifier. This identifier is the unique key that identifies a DB
    cluster."""

    db_cluster_parameter_group: Optional[str] = Field(default=UNSET, alias="DBClusterParameterGroup")
    """Specifies the name of the DB cluster parameter group for the DB cluster."""

    db_subnet_group: Optional[str] = Field(default=UNSET, alias="DBSubnetGroup")
    """Specifies information on the subnet group associated with the DB cluster, including the name, description, and
    subnets in the subnet group."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """Specifies the current state of this DB cluster."""

    percent_progress: Optional[str] = Field(default=UNSET, alias="PercentProgress")
    """Specifies the progress of the operation as a percentage."""

    earliest_restorable_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EarliestRestorableTime")
    """Specifies the earliest time to which a database can be restored with point-in-time restore."""

    endpoint: Optional[str] = Field(default=UNSET, alias="Endpoint")
    """Specifies the connection endpoint for the primary instance of the DB cluster."""

    reader_endpoint: Optional[str] = Field(default=UNSET, alias="ReaderEndpoint")
    """The reader endpoint for the DB cluster. The reader endpoint for a DB cluster load-balances connections across the
    Read Replicas that are available in a DB cluster. As clients request new connections to the reader endpoint, Neptune
    distributes the connection requests among the Read Replicas in the DB cluster. This functionality can help balance
    your read workload across multiple Read Replicas in your DB cluster. If a failover occurs, and the Read Replica that
    you are connected to is promoted to be the primary instance, your connection is dropped. To continue sending your
    read workload to other"""

    multi_az: Optional[bool] = Field(default=UNSET, alias="MultiAZ")
    """Specifies whether the DB cluster has instances in multiple Availability Zones."""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """Provides the name of the database engine to be used for this DB cluster."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """Indicates the database engine version."""

    latest_restorable_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LatestRestorableTime")
    """Specifies the latest time to which a database can be restored with point-in-time restore."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """Specifies the port that the database engine is listening on."""

    master_username: Optional[str] = Field(default=UNSET, alias="MasterUsername")
    """Not supported by Neptune."""

    db_cluster_option_group_memberships: Optional[list[DbClusterOptionGroupStatus]] = Field(
        default=UNSET, alias="DBClusterOptionGroupMemberships"
    )
    """Not supported by Neptune."""

    preferred_backup_window: Optional[str] = Field(default=UNSET, alias="PreferredBackupWindow")
    """Specifies the daily time range during which automated backups are created if automated backups are enabled, as
    determined by the BackupRetentionPeriod."""

    preferred_maintenance_window: Optional[str] = Field(default=UNSET, alias="PreferredMaintenanceWindow")
    """Specifies the weekly time range during which system maintenance can occur, in Universal Coordinated Time
    (UTC)."""

    replication_source_identifier: Optional[str] = Field(default=UNSET, alias="ReplicationSourceIdentifier")
    """Not supported by Neptune."""

    read_replica_identifiers: Optional[list[str]] = Field(default=UNSET, alias="ReadReplicaIdentifiers")
    """Contains one or more identifiers of the Read Replicas associated with this DB cluster."""

    db_cluster_members: Optional[list[DbClusterMember]] = Field(default=UNSET, alias="DBClusterMembers")
    """Provides the list of instances that make up the DB cluster."""

    vpc_security_groups: Optional[list[VpcSecurityGroupMembership]] = Field(default=UNSET, alias="VpcSecurityGroups")
    """Provides a list of VPC security groups that the DB cluster belongs to."""

    hosted_zone_id: Optional[str] = Field(default=UNSET, alias="HostedZoneId")
    """Specifies the ID that Amazon Route 53 assigns when you create a hosted zone."""

    storage_encrypted: Optional[bool] = Field(default=UNSET, alias="StorageEncrypted")
    """Specifies whether the DB cluster is encrypted."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """If StorageEncrypted is true, the Amazon KMS key identifier for the encrypted DB cluster."""

    db_cluster_resource_id: Optional[str] = Field(default=UNSET, alias="DbClusterResourceId")
    """The Amazon Region-unique, immutable identifier for the DB cluster. This identifier is found in Amazon CloudTrail
    log entries whenever the Amazon KMS key for the DB cluster is accessed."""

    db_cluster_arn: Optional[str] = Field(default=UNSET, alias="DBClusterArn")
    """The Amazon Resource Name (ARN) for the DB cluster."""

    associated_roles: Optional[list[DbClusterRole]] = Field(default=UNSET, alias="AssociatedRoles")
    """Provides a list of the Amazon Identity and Access Management (IAM) roles that are associated with the DB cluster.
    IAM roles that are associated with a DB cluster grant permission for the DB cluster to access other Amazon services
    on your behalf."""

    iam_database_authentication_enabled: Optional[bool] = Field(default=UNSET, alias="IAMDatabaseAuthenticationEnabled")
    """True if mapping of Amazon Identity and Access Management (IAM) accounts to database accounts is enabled, and
    otherwise false."""

    clone_group_id: Optional[str] = Field(default=UNSET, alias="CloneGroupId")
    """Identifies the clone group to which the DB cluster is associated."""

    cluster_create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ClusterCreateTime")
    """Specifies the time when the DB cluster was created, in Universal Coordinated Time (UTC)."""

    copy_tags_to_snapshot: Optional[bool] = Field(default=UNSET, alias="CopyTagsToSnapshot")
    """If set to true, tags are copied to any snapshot of the DB cluster that is created."""

    enabled_cloudwatch_logs_exports: Optional[list[str]] = Field(default=UNSET, alias="EnabledCloudwatchLogsExports")
    """A list of the log types that this DB cluster is configured to export to CloudWatch Logs. Valid log types are:
    audit (to publish audit logs to CloudWatch) and slowquery (to publish slow-query logs to CloudWatch). See Publishing
    Neptune logs to Amazon CloudWatch logs."""

    pending_modified_values: Optional[ClusterPendingModifiedValues] = Field(
        default=UNSET, alias="PendingModifiedValues"
    )
    deletion_protection: Optional[bool] = Field(default=UNSET, alias="DeletionProtection")
    """Indicates whether or not the DB cluster has deletion protection enabled. The database can't be deleted when
    deletion protection is enabled."""

    cross_account_clone: Optional[bool] = Field(default=UNSET, alias="CrossAccountClone")
    """If set to true, the DB cluster can be cloned across accounts."""

    automatic_restart_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AutomaticRestartTime")
    """Time at which the DB cluster will be automatically restarted."""

    serverless_v2_scaling_configuration: Optional[ServerlessV2ScalingConfigurationInfo] = Field(
        default=UNSET, alias="ServerlessV2ScalingConfiguration"
    )
    global_cluster_identifier: Optional[str] = Field(default=UNSET, alias="GlobalClusterIdentifier")
    """Contains a user-supplied global database cluster identifier. This identifier is the unique key that identifies a
    global database."""

    io_optimized_next_allowed_modification_time: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="IOOptimizedNextAllowedModificationTime"
    )
    """The next time you can modify the DB cluster to use the iopt1 storage type."""

    storage_type: Optional[str] = Field(default=UNSET, alias="StorageType")
    """The storage type used by the DB cluster. Valid Values: standard – ( the default ) Provides cost-effective
    database storage for applications with moderate to small I/O usage. iopt1 – Enables I/O-Optimized storage that's
    designed to meet the needs of I/O-intensive graph workloads that require predictable pricing with low I/O latency
    and consistent I/O throughput. Neptune I/O-Optimized storage is only available starting with engine release
    1.3.0.0."""

    network_type: Optional[str] = Field(default=UNSET, alias="NetworkType")
    """The network type of the DB cluster. Valid Values: IPV4 – The DB cluster uses only IPv4 addresses for
    communication. DUAL – The DB cluster uses both IPv4 and IPv6 addresses for communication."""


class DbClusterDict(TypedDict):
    allocated_storage: NotRequired[int]
    availability_zones: NotRequired[list[str]]
    backup_retention_period: NotRequired[int]
    character_set_name: NotRequired[str]
    database_name: NotRequired[str]
    db_cluster_identifier: NotRequired[str]
    db_cluster_parameter_group: NotRequired[str]
    db_subnet_group: NotRequired[str]
    status: NotRequired[str]
    percent_progress: NotRequired[str]
    earliest_restorable_time: NotRequired[RFC3339DateTime]
    endpoint: NotRequired[str]
    reader_endpoint: NotRequired[str]
    multi_az: NotRequired[bool]
    engine: NotRequired[str]
    engine_version: NotRequired[str]
    latest_restorable_time: NotRequired[RFC3339DateTime]
    port: NotRequired[int]
    master_username: NotRequired[str]
    db_cluster_option_group_memberships: NotRequired[list[DbClusterOptionGroupStatusDict]]
    preferred_backup_window: NotRequired[str]
    preferred_maintenance_window: NotRequired[str]
    replication_source_identifier: NotRequired[str]
    read_replica_identifiers: NotRequired[list[str]]
    db_cluster_members: NotRequired[list[DbClusterMemberDict]]
    vpc_security_groups: NotRequired[list[VpcSecurityGroupMembershipDict]]
    hosted_zone_id: NotRequired[str]
    storage_encrypted: NotRequired[bool]
    kms_key_id: NotRequired[str]
    db_cluster_resource_id: NotRequired[str]
    db_cluster_arn: NotRequired[str]
    associated_roles: NotRequired[list[DbClusterRoleDict]]
    iam_database_authentication_enabled: NotRequired[bool]
    clone_group_id: NotRequired[str]
    cluster_create_time: NotRequired[RFC3339DateTime]
    copy_tags_to_snapshot: NotRequired[bool]
    enabled_cloudwatch_logs_exports: NotRequired[list[str]]
    pending_modified_values: NotRequired[ClusterPendingModifiedValuesDict]
    deletion_protection: NotRequired[bool]
    cross_account_clone: NotRequired[bool]
    automatic_restart_time: NotRequired[RFC3339DateTime]
    serverless_v2_scaling_configuration: NotRequired[ServerlessV2ScalingConfigurationInfoDict]
    global_cluster_identifier: NotRequired[str]
    io_optimized_next_allowed_modification_time: NotRequired[RFC3339DateTime]
    storage_type: NotRequired[str]
    network_type: NotRequired[str]
