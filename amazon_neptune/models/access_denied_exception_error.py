from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AccessDeniedExceptionError(SdkBaseModel):
    message: str
    """A message describing the problem."""


class AccessDeniedExceptionErrorDict(TypedDict):
    message: str
