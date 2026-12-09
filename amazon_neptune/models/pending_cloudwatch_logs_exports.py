from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PendingCloudwatchLogsExports(SdkBaseModel):
    log_types_to_enable: Optional[list[str]] = Field(default=UNSET, alias="LogTypesToEnable")
    """Log types that are in the process of being deactivated. After they are deactivated, these log types aren't
    exported to CloudWatch Logs."""

    log_types_to_disable: Optional[list[str]] = Field(default=UNSET, alias="LogTypesToDisable")
    """Log types that are in the process of being enabled. After they are enabled, these log types are exported to
    CloudWatch Logs."""


class PendingCloudwatchLogsExportsDict(TypedDict):
    log_types_to_enable: NotRequired[list[str]]
    log_types_to_disable: NotRequired[list[str]]
