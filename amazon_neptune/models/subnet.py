from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .availability_zone import AvailabilityZone, AvailabilityZoneDict


class Subnet(SdkBaseModel):
    subnet_identifier: Optional[str] = Field(default=UNSET, alias="SubnetIdentifier")
    """Specifies the identifier of the subnet."""

    subnet_availability_zone: Optional[AvailabilityZone] = Field(default=UNSET, alias="SubnetAvailabilityZone")
    subnet_status: Optional[str] = Field(default=UNSET, alias="SubnetStatus")
    """Specifies the status of the subnet."""


class SubnetDict(TypedDict):
    subnet_identifier: NotRequired[str]
    subnet_availability_zone: NotRequired[AvailabilityZoneDict]
    subnet_status: NotRequired[str]
