from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DoubleRange(SdkBaseModel):
    from_: Optional[float] = Field(default=UNSET, alias="From")
    """The minimum value in the range."""

    to: Optional[float] = Field(default=UNSET, alias="To")
    """The maximum value in the range."""


class DoubleRangeDict(TypedDict):
    from_: NotRequired[float]
    to: NotRequired[float]
