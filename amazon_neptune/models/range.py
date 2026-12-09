from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Range(SdkBaseModel):
    from_: Optional[int] = Field(default=UNSET, alias="From")
    """The minimum value in the range."""

    to: Optional[int] = Field(default=UNSET, alias="To")
    """The maximum value in the range."""

    step: Optional[int] = Field(default=UNSET, alias="Step")
    """The step value for the range. For example, if you have a range of 5,000 to 10,000, with a step value of 1,000,
    the valid values start at 5,000 and step up by 1,000. Even though 7,500 is within the range, it isn't a valid value
    for the range. The valid values are 5,000, 6,000, 7,000, 8,000..."""


class RangeDict(TypedDict):
    from_: NotRequired[int]
    to: NotRequired[int]
    step: NotRequired[int]
