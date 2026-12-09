from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_creating import StatusCreatingOrStr
from .vector_search_configuration import VectorSearchConfiguration, VectorSearchConfigurationDict


class StartGraphOutput(SdkBaseModel):
    id: str
    """The unique identifier of the graph."""

    name: str
    """The name of the graph."""

    arn: str
    """The ARN associated with the graph."""

    status: Optional[StatusCreatingOrStr] = UNSET
    """The status of the graph."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The reason that the graph has this status."""

    create_time: Optional[str] = Field(default=UNSET, alias="createTime")
    """The time at which the graph was created."""

    provisioned_memory: Optional[int] = Field(default=UNSET, alias="provisionedMemory")
    """The number of memory-optimized Neptune Capacity Units (m-NCUs) allocated to the graph."""

    endpoint: Optional[str] = UNSET
    """The graph endpoint."""

    public_connectivity: Optional[bool] = Field(default=UNSET, alias="publicConnectivity")
    """If true, the graph has a public endpoint, otherwise not."""

    vector_search_configuration: Optional[VectorSearchConfiguration] = Field(
        default=UNSET, alias="vectorSearchConfiguration"
    )
    replica_count: Optional[int] = Field(default=UNSET, alias="replicaCount")
    """The number of replicas for the graph."""

    kms_key_identifier: Optional[str] = Field(default=UNSET, alias="kmsKeyIdentifier")
    """The ID of the KMS key used to encrypt and decrypt graph data."""

    source_snapshot_id: Optional[str] = Field(default=UNSET, alias="sourceSnapshotId")
    """The ID of the snapshot from which the graph was created, if it was created from a snapshot."""

    deletion_protection: Optional[bool] = Field(default=UNSET, alias="deletionProtection")
    """If true, deletion protection is enabled for the graph."""

    build_number: Optional[str] = Field(default=UNSET, alias="buildNumber")
    """The build number of the graph."""


class StartGraphOutputDict(TypedDict):
    id: str
    name: str
    arn: str
    status: NotRequired[StatusCreatingOrStr]
    status_reason: NotRequired[str]
    create_time: NotRequired[str]
    provisioned_memory: NotRequired[int]
    endpoint: NotRequired[str]
    public_connectivity: NotRequired[bool]
    vector_search_configuration: NotRequired[VectorSearchConfigurationDict]
    replica_count: NotRequired[int]
    kms_key_identifier: NotRequired[str]
    source_snapshot_id: NotRequired[str]
    deletion_protection: NotRequired[bool]
    build_number: NotRequired[str]
