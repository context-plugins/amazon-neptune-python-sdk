from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ResourceNotFoundException(SdkBaseModel):
    message: str
    """A message describing the problem."""


class ResourceNotFoundExceptionDict(TypedDict):
    message: str
