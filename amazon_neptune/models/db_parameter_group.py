from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbParameterGroup(SdkBaseModel):
    db_parameter_group_name: Optional[str] = Field(default=UNSET, alias="DBParameterGroupName")
    """Provides the name of the DB parameter group."""

    db_parameter_group_family: Optional[str] = Field(default=UNSET, alias="DBParameterGroupFamily")
    """Provides the name of the DB parameter group family that this DB parameter group is compatible with."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Provides the customer-specified description for this DB parameter group."""

    db_parameter_group_arn: Optional[str] = Field(default=UNSET, alias="DBParameterGroupArn")
    """The Amazon Resource Name (ARN) for the DB parameter group."""


class DbParameterGroupDict(TypedDict):
    db_parameter_group_name: NotRequired[str]
    db_parameter_group_family: NotRequired[str]
    description: NotRequired[str]
    db_parameter_group_arn: NotRequired[str]
