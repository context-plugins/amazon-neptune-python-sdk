from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ThrottlingExceptionError(SdkBaseModel):
    message: str
    """A message describing the problem."""


class ThrottlingExceptionErrorDict(TypedDict):
    message: str
