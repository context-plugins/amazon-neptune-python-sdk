from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason_amazon_neptune_exporttasks_api import ReasonAmazonNeptuneExporttasksApiOrStr


class ConflictExceptionError(SdkBaseModel):
    message: str
    """A message describing the problem."""

    reason: Optional[ReasonAmazonNeptuneExporttasksApiOrStr] = UNSET
    """The reason for the conflict exception."""


class ConflictExceptionErrorDict(TypedDict):
    message: str
    reason: NotRequired[ReasonAmazonNeptuneExporttasksApiOrStr]
