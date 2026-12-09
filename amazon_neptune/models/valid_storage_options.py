from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .double_range import DoubleRange, DoubleRangeDict
from .range import Range, RangeDict


class ValidStorageOptions(SdkBaseModel):
    storage_type: Optional[str] = Field(default=UNSET, alias="StorageType")
    """Not applicable. In Neptune the storage type is managed at the DB Cluster level."""

    storage_size: Optional[list[Range]] = Field(default=UNSET, alias="StorageSize")
    """Not applicable. In Neptune the storage type is managed at the DB Cluster level."""

    provisioned_iops: Optional[list[Range]] = Field(default=UNSET, alias="ProvisionedIops")
    """Not applicable. In Neptune the storage type is managed at the DB Cluster level."""

    iops_to_storage_ratio: Optional[list[DoubleRange]] = Field(default=UNSET, alias="IopsToStorageRatio")
    """Not applicable. In Neptune the storage type is managed at the DB Cluster level."""


class ValidStorageOptionsDict(TypedDict):
    storage_type: NotRequired[str]
    storage_size: NotRequired[list[RangeDict]]
    provisioned_iops: NotRequired[list[RangeDict]]
    iops_to_storage_ratio: NotRequired[list[DoubleRangeDict]]
