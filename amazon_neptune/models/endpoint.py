from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Endpoint(SdkBaseModel):
    address: Optional[str] = Field(default=UNSET, alias="Address")
    """Specifies the DNS address of the DB instance."""

    port: Optional[int] = Field(default=UNSET, alias="Port")
    """Specifies the port that the database engine is listening on."""

    hosted_zone_id: Optional[str] = Field(default=UNSET, alias="HostedZoneId")
    """Specifies the ID that Amazon Route 53 assigns when you create a hosted zone."""


class EndpointDict(TypedDict):
    address: NotRequired[str]
    port: NotRequired[int]
    hosted_zone_id: NotRequired[str]
