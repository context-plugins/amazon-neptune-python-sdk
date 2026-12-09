from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .valid_db_instance_modifications_message import (
    ValidDbInstanceModificationsMessage,
    ValidDbInstanceModificationsMessageDict,
)


class DescribeValidDbInstanceModificationsResult(SdkBaseModel):
    valid_db_instance_modifications_message: Optional[ValidDbInstanceModificationsMessage] = Field(
        default=UNSET, alias="ValidDBInstanceModificationsMessage"
    )


class DescribeValidDbInstanceModificationsResultDict(TypedDict):
    valid_db_instance_modifications_message: NotRequired[ValidDbInstanceModificationsMessageDict]
