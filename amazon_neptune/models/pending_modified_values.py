from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pending_cloudwatch_logs_exports import PendingCloudwatchLogsExports, PendingCloudwatchLogsExportsDict


class PendingModifiedValues(SdkBaseModel):
    db_instance_class: Optional[str] = Field(default=UNSET, alias="DBInstanceClass")
    """Contains the new DBInstanceClass for the DB instance that will be applied or is currently being applied."""

    allocated_storage: Optional[int] = Field(default=UNSET, alias="AllocatedStorage")
    """Contains the new AllocatedStorage size for the DB instance that will be applied or is currently being applied."""

    master_user_password: Optional[str] = Field(default=UNSET, alias="MasterUserPassword")
    """Not supported by Neptune."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """Specifies the pending port for the DB instance."""

    backup_retention_period: Optional[int] = Field(default=UNSET, alias="BackupRetentionPeriod")
    """Specifies the pending number of days for which automated backups are retained."""

    multi_az: Optional[bool] = Field(default=UNSET, alias="MultiAZ")
    """Indicates that the Single-AZ DB instance is to change to a Multi-AZ deployment."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """Indicates the database engine version."""

    license_model: Optional[str] = Field(default=UNSET, alias="LicenseModel")
    """Not supported by Neptune."""

    iops: Optional[int] = Field(default=UNSET, alias="Iops")
    """Specifies the new Provisioned IOPS value for the DB instance that will be applied or is currently being
    applied."""

    db_instance_identifier: Optional[str] = Field(default=UNSET, alias="DBInstanceIdentifier")
    """Contains the new DBInstanceIdentifier for the DB instance that will be applied or is currently being applied."""

    storage_type: Optional[str] = Field(default=UNSET, alias="StorageType")
    """Not applicable. In Neptune the storage type is managed at the DB Cluster level."""

    ca_certificate_identifier: Optional[str] = Field(default=UNSET, alias="CACertificateIdentifier")
    """Specifies the identifier of the CA certificate for the DB instance."""

    db_subnet_group_name: Optional[str] = Field(default=UNSET, alias="DBSubnetGroupName")
    """The new DB subnet group for the DB instance."""

    pending_cloudwatch_logs_exports: Optional[PendingCloudwatchLogsExports] = Field(
        default=UNSET, alias="PendingCloudwatchLogsExports"
    )


class PendingModifiedValuesDict(TypedDict):
    db_instance_class: NotRequired[str]
    allocated_storage: NotRequired[int]
    master_user_password: NotRequired[str]
    port: NotRequired[int]
    backup_retention_period: NotRequired[int]
    multi_az: NotRequired[bool]
    engine_version: NotRequired[str]
    license_model: NotRequired[str]
    iops: NotRequired[int]
    db_instance_identifier: NotRequired[str]
    storage_type: NotRequired[str]
    ca_certificate_identifier: NotRequired[str]
    db_subnet_group_name: NotRequired[str]
    pending_cloudwatch_logs_exports: NotRequired[PendingCloudwatchLogsExportsDict]
