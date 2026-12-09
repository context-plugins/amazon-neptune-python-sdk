from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InternalServerExceptionError(SdkBaseModel):
    message: str
    """A message describing the problem."""


class InternalServerExceptionErrorDict(TypedDict):
    message: str
