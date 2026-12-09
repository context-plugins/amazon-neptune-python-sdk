from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeValidDbInstanceModificationsMessage(SdkBaseModel):
    db_instance_identifier: str = Field(alias="DBInstanceIdentifier")
    """The customer identifier or the ARN of your DB instance."""


class DescribeValidDbInstanceModificationsMessageDict(TypedDict):
    db_instance_identifier: str
