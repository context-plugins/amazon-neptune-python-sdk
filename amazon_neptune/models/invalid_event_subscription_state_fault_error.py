from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidEventSubscriptionStateFaultError(SdkBaseModel):
    message: Optional[str] = UNSET
    """A message describing the details of the problem."""


class InvalidEventSubscriptionStateFaultErrorDict(TypedDict):
    message: NotRequired[str]
