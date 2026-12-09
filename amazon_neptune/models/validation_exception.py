from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason import ReasonOrStr


class ValidationException(SdkBaseModel):
    message: str
    """A message describing the problem."""

    reason: Optional[ReasonOrStr] = UNSET
    """The reason that the resource could not be validated."""


class ValidationExceptionDict(TypedDict):
    message: str
    reason: NotRequired[ReasonOrStr]
