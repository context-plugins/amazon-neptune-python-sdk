from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ThrottlingException(SdkBaseModel):
    message: str
    """A message describing the problem."""


class ThrottlingExceptionDict(TypedDict):
    message: str
