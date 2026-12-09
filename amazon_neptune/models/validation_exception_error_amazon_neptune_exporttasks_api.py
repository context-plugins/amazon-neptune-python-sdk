from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason_constraintviolation import ReasonConstraintviolationOrStr


class ValidationExceptionErrorAmazonNeptuneExporttasksApi(SdkBaseModel):
    message: str
    """A message describing the problem."""

    reason: Optional[ReasonConstraintviolationOrStr] = UNSET
    """The reason that the resource could not be validated."""


class ValidationExceptionErrorAmazonNeptuneExporttasksApiDict(TypedDict):
    message: str
    reason: NotRequired[ReasonConstraintviolationOrStr]
