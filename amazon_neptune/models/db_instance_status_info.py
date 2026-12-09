from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbInstanceStatusInfo(SdkBaseModel):
    status_type: Optional[str] = Field(default=UNSET, alias="StatusType")
    """This value is currently "read replication."
    """

    normal: Optional[bool] = Field(default=UNSET, alias="Normal")
    """Boolean value that is true if the instance is operating normally, or false if the instance is in an error
    state."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """Status of the DB instance. For a StatusType of read replica, the values can be replicating, error, stopped, or
    terminated."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """Details of the error if there is an error for the instance. If the instance is not in an error state, this value
    is blank."""


class DbInstanceStatusInfoDict(TypedDict):
    status_type: NotRequired[str]
    normal: NotRequired[bool]
    status: NotRequired[str]
    message: NotRequired[str]
