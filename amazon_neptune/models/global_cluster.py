from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .failover_state import FailoverState, FailoverStateDict
from .global_cluster_member import GlobalClusterMember, GlobalClusterMemberDict
from .tag_model import TagModel, TagModelDict


class GlobalCluster(SdkBaseModel):
    global_cluster_identifier: Optional[str] = Field(default=UNSET, alias="GlobalClusterIdentifier")
    """Contains a user-supplied global database cluster identifier. This identifier is the unique key that identifies a
    global database."""

    global_cluster_resource_id: Optional[str] = Field(default=UNSET, alias="GlobalClusterResourceId")
    """An immutable identifier for the global database that is unique within all regions. This identifier is found in
    CloudTrail log entries whenever the KMS key for the DB cluster is accessed."""

    global_cluster_arn: Optional[str] = Field(default=UNSET, alias="GlobalClusterArn")
    """The Amazon Resource Name (ARN) for the global database."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """Specifies the current state of this global database."""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The Neptune database engine used by the global database ("neptune")."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The Neptune engine version used by the global database."""

    database_name: Optional[str] = Field(default=UNSET, alias="DatabaseName")
    """The default database name within the new global database cluster."""

    storage_encrypted: Optional[bool] = Field(default=UNSET, alias="StorageEncrypted")
    """The storage encryption setting for the global database."""

    deletion_protection: Optional[bool] = Field(default=UNSET, alias="DeletionProtection")
    """The deletion protection setting for the global database."""

    global_cluster_members: Optional[list[GlobalClusterMember]] = Field(default=UNSET, alias="GlobalClusterMembers")
    """A list of cluster ARNs and instance ARNs for all the DB clusters that are part of the global database."""

    failover_state: Optional[FailoverState] = Field(default=UNSET, alias="FailoverState")
    tag_list: Optional[list[TagModel]] = Field(default=UNSET, alias="TagList")
    """A list of global cluster tags."""


class GlobalClusterDict(TypedDict):
    global_cluster_identifier: NotRequired[str]
    global_cluster_resource_id: NotRequired[str]
    global_cluster_arn: NotRequired[str]
    status: NotRequired[str]
    engine: NotRequired[str]
    engine_version: NotRequired[str]
    database_name: NotRequired[str]
    storage_encrypted: NotRequired[bool]
    deletion_protection: NotRequired[bool]
    global_cluster_members: NotRequired[list[GlobalClusterMemberDict]]
    failover_state: NotRequired[FailoverStateDict]
    tag_list: NotRequired[list[TagModelDict]]
