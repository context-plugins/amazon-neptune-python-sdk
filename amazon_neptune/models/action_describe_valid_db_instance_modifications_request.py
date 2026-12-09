from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDescribeValidDbInstanceModificationsRequest(SdkBaseModel):
    action: Literal["DescribeValidDBInstanceModifications"] = Field(
        default="DescribeValidDBInstanceModifications", alias="Action"
    )
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    db_instance_identifier: str = Field(alias="DBInstanceIdentifier")
    """The customer identifier or the ARN of your DB instance."""


class ActionDescribeValidDbInstanceModificationsRequestDict(TypedDict):
    action: Literal["DescribeValidDBInstanceModifications"]
    version: Literal["2014-10-31"]
    db_instance_identifier: str
