from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .db_instance_status_info import DbInstanceStatusInfo, DbInstanceStatusInfoDict
from .db_parameter_group_status import DbParameterGroupStatus, DbParameterGroupStatusDict
from .db_security_group_membership import DbSecurityGroupMembership, DbSecurityGroupMembershipDict
from .db_subnet_group import DbSubnetGroup, DbSubnetGroupDict
from .domain_membership import DomainMembership, DomainMembershipDict
from .endpoint import Endpoint, EndpointDict
from .option_group_membership import OptionGroupMembership, OptionGroupMembershipDict
from .pending_modified_values import PendingModifiedValues, PendingModifiedValuesDict
from .vpc_security_group_membership import VpcSecurityGroupMembership, VpcSecurityGroupMembershipDict


class DbInstance(SdkBaseModel):
    db_instance_identifier: Optional[str] = Field(default=UNSET, alias="DBInstanceIdentifier")
    """Contains a user-supplied database identifier. This identifier is the unique key that identifies a DB instance."""

    db_instance_class: Optional[str] = Field(default=UNSET, alias="DBInstanceClass")
    """Contains the name of the compute and memory capacity class of the DB instance."""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """Provides the name of the database engine to be used for this DB instance."""

    db_instance_status: Optional[str] = Field(default=UNSET, alias="DBInstanceStatus")
    """Specifies the current state of this database."""

    master_username: Optional[str] = Field(default=UNSET, alias="MasterUsername")
    """Not supported by Neptune."""

    db_name: Optional[str] = Field(default=UNSET, alias="DBName")
    """The database name."""

    endpoint: Optional[Endpoint] = Field(default=UNSET, alias="Endpoint")
    allocated_storage: Optional[int] = Field(default=UNSET, alias="AllocatedStorage")
    """Not supported by Neptune."""

    instance_create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="InstanceCreateTime")
    """Provides the date and time the DB instance was created."""

    preferred_backup_window: Optional[str] = Field(default=UNSET, alias="PreferredBackupWindow")
    """Specifies the daily time range during which automated backups are created if automated backups are enabled, as
    determined by the BackupRetentionPeriod."""

    backup_retention_period: Optional[int] = Field(default=UNSET, alias="BackupRetentionPeriod")
    """Specifies the number of days for which automatic DB snapshots are retained."""

    db_security_groups: Optional[list[DbSecurityGroupMembership]] = Field(default=UNSET, alias="DBSecurityGroups")
    """Provides List of DB security group elements containing only DBSecurityGroup.Name and DBSecurityGroup.Status
    subelements."""

    vpc_security_groups: Optional[list[VpcSecurityGroupMembership]] = Field(default=UNSET, alias="VpcSecurityGroups")
    """Provides a list of VPC security group elements that the DB instance belongs to."""

    db_parameter_groups: Optional[list[DbParameterGroupStatus]] = Field(default=UNSET, alias="DBParameterGroups")
    """Provides the list of DB parameter groups applied to this DB instance."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """Specifies the name of the Availability Zone the DB instance is located in."""

    db_subnet_group: Optional[DbSubnetGroup] = Field(default=UNSET, alias="DBSubnetGroup")
    preferred_maintenance_window: Optional[str] = Field(default=UNSET, alias="PreferredMaintenanceWindow")
    """Specifies the weekly time range during which system maintenance can occur, in Universal Coordinated Time
    (UTC)."""

    pending_modified_values: Optional[PendingModifiedValues] = Field(default=UNSET, alias="PendingModifiedValues")
    latest_restorable_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LatestRestorableTime")
    """Specifies the latest time to which a database can be restored with point-in-time restore."""

    multi_az: Optional[bool] = Field(default=UNSET, alias="MultiAZ")
    """Specifies if the DB instance is a Multi-AZ deployment."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """Indicates the database engine version."""

    auto_minor_version_upgrade: Optional[bool] = Field(default=UNSET, alias="AutoMinorVersionUpgrade")
    """Indicates that minor version patches are applied automatically."""

    read_replica_source_db_instance_identifier: Optional[str] = Field(
        default=UNSET, alias="ReadReplicaSourceDBInstanceIdentifier"
    )
    """Contains the identifier of the source DB instance if this DB instance is a Read Replica."""

    read_replica_db_instance_identifiers: Optional[list[str]] = Field(
        default=UNSET, alias="ReadReplicaDBInstanceIdentifiers"
    )
    """Contains one or more identifiers of the Read Replicas associated with this DB instance."""

    read_replica_db_cluster_identifiers: Optional[list[str]] = Field(
        default=UNSET, alias="ReadReplicaDBClusterIdentifiers"
    )
    """Contains one or more identifiers of DB clusters that are Read Replicas of this DB instance."""

    license_model: Optional[str] = Field(default=UNSET, alias="LicenseModel")
    """License model information for this DB instance."""

    iops: Optional[int] = Field(default=UNSET, alias="Iops")
    """Specifies the Provisioned IOPS (I/O operations per second) value."""

    option_group_memberships: Optional[list[OptionGroupMembership]] = Field(
        default=UNSET, alias="OptionGroupMemberships"
    )
    """(Not supported by Neptune)"""

    character_set_name: Optional[str] = Field(default=UNSET, alias="CharacterSetName")
    """(Not supported by Neptune)"""

    secondary_availability_zone: Optional[str] = Field(default=UNSET, alias="SecondaryAvailabilityZone")
    """If present, specifies the name of the secondary Availability Zone for a DB instance with multi-AZ support."""

    publicly_accessible: Optional[bool] = Field(default=UNSET, alias="PubliclyAccessible")
    """Indicates whether the DB instance is publicly accessible. When the DB instance is publicly accessible and you
    connect from outside of the DB instance's virtual private cloud (VPC), its Domain Name System (DNS) endpoint
    resolves to the public IP address. When you connect from within the same VPC as the DB instance, the endpoint
    resolves to the private IP address. Access to the DB instance is ultimately controlled by the security group it
    uses. That public access isn't permitted if the security group assigned to the DB cluster doesn't permit it. When
    the DB instance isn't publicly accessible, it"""

    status_infos: Optional[list[DbInstanceStatusInfo]] = Field(default=UNSET, alias="StatusInfos")
    """The status of a Read Replica. If the instance is not a Read Replica, this is blank."""

    storage_type: Optional[str] = Field(default=UNSET, alias="StorageType")
    """Specifies the storage type associated with the DB instance."""

    tde_credential_arn: Optional[str] = Field(default=UNSET, alias="TdeCredentialArn")
    """The ARN from the key store with which the instance is associated for TDE encryption."""

    db_instance_port: Optional[int] = Field(default=UNSET, alias="DbInstancePort")
    """Specifies the port that the DB instance listens on. If the DB instance is part of a DB cluster, this can be a
    different port than the DB cluster port."""

    db_cluster_identifier: Optional[str] = Field(default=UNSET, alias="DBClusterIdentifier")
    """If the DB instance is a member of a DB cluster, contains the name of the DB cluster that the DB instance is a
    member of."""

    storage_encrypted: Optional[bool] = Field(default=UNSET, alias="StorageEncrypted")
    """Not supported: The encryption for DB instances is managed by the DB cluster."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """Not supported: The encryption for DB instances is managed by the DB cluster."""

    dbi_resource_id: Optional[str] = Field(default=UNSET, alias="DbiResourceId")
    """The Amazon Region-unique, immutable identifier for the DB instance. This identifier is found in Amazon CloudTrail
    log entries whenever the Amazon KMS key for the DB instance is accessed."""

    ca_certificate_identifier: Optional[str] = Field(default=UNSET, alias="CACertificateIdentifier")
    """The identifier of the CA certificate for this DB instance."""

    domain_memberships: Optional[list[DomainMembership]] = Field(default=UNSET, alias="DomainMemberships")
    """Not supported"""

    copy_tags_to_snapshot: Optional[bool] = Field(default=UNSET, alias="CopyTagsToSnapshot")
    """Specifies whether tags are copied from the DB instance to snapshots of the DB instance."""

    monitoring_interval: Optional[int] = Field(default=UNSET, alias="MonitoringInterval")
    """The interval, in seconds, between points when Enhanced Monitoring metrics are collected for the DB instance."""

    enhanced_monitoring_resource_arn: Optional[str] = Field(default=UNSET, alias="EnhancedMonitoringResourceArn")
    """The Amazon Resource Name (ARN) of the Amazon CloudWatch Logs log stream that receives the Enhanced Monitoring
    metrics data for the DB instance."""

    monitoring_role_arn: Optional[str] = Field(default=UNSET, alias="MonitoringRoleArn")
    """The ARN for the IAM role that permits Neptune to send Enhanced Monitoring metrics to Amazon CloudWatch Logs."""

    promotion_tier: Optional[int] = Field(default=UNSET, alias="PromotionTier")
    """A value that specifies the order in which a Read Replica is promoted to the primary instance after a failure of
    the existing primary instance."""

    db_instance_arn: Optional[str] = Field(default=UNSET, alias="DBInstanceArn")
    """The Amazon Resource Name (ARN) for the DB instance."""

    timezone: Optional[str] = Field(default=UNSET, alias="Timezone")
    """Not supported."""

    iam_database_authentication_enabled: Optional[bool] = Field(default=UNSET, alias="IAMDatabaseAuthenticationEnabled")
    """True if Amazon Identity and Access Management (IAM) authentication is enabled, and otherwise false."""

    performance_insights_enabled: Optional[bool] = Field(default=UNSET, alias="PerformanceInsightsEnabled")
    """(Not supported by Neptune)"""

    performance_insights_kms_key_id: Optional[str] = Field(default=UNSET, alias="PerformanceInsightsKMSKeyId")
    """(Not supported by Neptune)"""

    enabled_cloudwatch_logs_exports: Optional[list[str]] = Field(default=UNSET, alias="EnabledCloudwatchLogsExports")
    """A list of log types that this DB instance is configured to export to CloudWatch Logs."""

    deletion_protection: Optional[bool] = Field(default=UNSET, alias="DeletionProtection")
    """Indicates whether or not the DB instance has deletion protection enabled. The instance can't be deleted when
    deletion protection is enabled. See Deleting a DB Instance."""

    network_type: Optional[str] = Field(default=UNSET, alias="NetworkType")
    """The network type of the DB instance. Inherited from the DB cluster. Valid Values: IPV4, DUAL"""


class DbInstanceDict(TypedDict):
    db_instance_identifier: NotRequired[str]
    db_instance_class: NotRequired[str]
    engine: NotRequired[str]
    db_instance_status: NotRequired[str]
    master_username: NotRequired[str]
    db_name: NotRequired[str]
    endpoint: NotRequired[EndpointDict]
    allocated_storage: NotRequired[int]
    instance_create_time: NotRequired[RFC3339DateTime]
    preferred_backup_window: NotRequired[str]
    backup_retention_period: NotRequired[int]
    db_security_groups: NotRequired[list[DbSecurityGroupMembershipDict]]
    vpc_security_groups: NotRequired[list[VpcSecurityGroupMembershipDict]]
    db_parameter_groups: NotRequired[list[DbParameterGroupStatusDict]]
    availability_zone: NotRequired[str]
    db_subnet_group: NotRequired[DbSubnetGroupDict]
    preferred_maintenance_window: NotRequired[str]
    pending_modified_values: NotRequired[PendingModifiedValuesDict]
    latest_restorable_time: NotRequired[RFC3339DateTime]
    multi_az: NotRequired[bool]
    engine_version: NotRequired[str]
    auto_minor_version_upgrade: NotRequired[bool]
    read_replica_source_db_instance_identifier: NotRequired[str]
    read_replica_db_instance_identifiers: NotRequired[list[str]]
    read_replica_db_cluster_identifiers: NotRequired[list[str]]
    license_model: NotRequired[str]
    iops: NotRequired[int]
    option_group_memberships: NotRequired[list[OptionGroupMembershipDict]]
    character_set_name: NotRequired[str]
    secondary_availability_zone: NotRequired[str]
    publicly_accessible: NotRequired[bool]
    status_infos: NotRequired[list[DbInstanceStatusInfoDict]]
    storage_type: NotRequired[str]
    tde_credential_arn: NotRequired[str]
    db_instance_port: NotRequired[int]
    db_cluster_identifier: NotRequired[str]
    storage_encrypted: NotRequired[bool]
    kms_key_id: NotRequired[str]
    dbi_resource_id: NotRequired[str]
    ca_certificate_identifier: NotRequired[str]
    domain_memberships: NotRequired[list[DomainMembershipDict]]
    copy_tags_to_snapshot: NotRequired[bool]
    monitoring_interval: NotRequired[int]
    enhanced_monitoring_resource_arn: NotRequired[str]
    monitoring_role_arn: NotRequired[str]
    promotion_tier: NotRequired[int]
    db_instance_arn: NotRequired[str]
    timezone: NotRequired[str]
    iam_database_authentication_enabled: NotRequired[bool]
    performance_insights_enabled: NotRequired[bool]
    performance_insights_kms_key_id: NotRequired[str]
    enabled_cloudwatch_logs_exports: NotRequired[list[str]]
    deletion_protection: NotRequired[bool]
    network_type: NotRequired[str]
