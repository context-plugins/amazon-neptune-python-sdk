from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidDbSubnetGroupStateFault(SdkBaseModel):
    message: Optional[str] = UNSET
    """A message describing the details of the problem."""


class InvalidDbSubnetGroupStateFaultDict(TypedDict):
    message: NotRequired[str]
