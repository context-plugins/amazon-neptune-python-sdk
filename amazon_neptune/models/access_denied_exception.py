from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AccessDeniedException(SdkBaseModel):
    message: str
    """A message describing the problem."""


class AccessDeniedExceptionDict(TypedDict):
    message: str
