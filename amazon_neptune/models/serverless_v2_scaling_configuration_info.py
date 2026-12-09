from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServerlessV2ScalingConfigurationInfo(SdkBaseModel):
    min_capacity: Optional[float] = Field(default=UNSET, alias="MinCapacity")
    """The minimum number of Neptune capacity units (NCUs) for a DB instance in a Neptune Serverless cluster. You can
    specify NCU values in half-step increments, such as 8, 8.5, 9, and so on."""

    max_capacity: Optional[float] = Field(default=UNSET, alias="MaxCapacity")
    """The maximum number of Neptune capacity units (NCUs) for a DB instance in a Neptune Serverless cluster. You can
    specify NCU values in half-step increments, such as 40, 40.5, 41, and so on."""


class ServerlessV2ScalingConfigurationInfoDict(TypedDict):
    min_capacity: NotRequired[float]
    max_capacity: NotRequired[float]
