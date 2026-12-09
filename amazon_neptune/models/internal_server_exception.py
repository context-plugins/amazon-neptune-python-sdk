from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InternalServerException(SdkBaseModel):
    message: str
    """A message describing the problem."""


class InternalServerExceptionDict(TypedDict):
    message: str
