from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ResourceNotFoundExceptionError(SdkBaseModel):
    message: str
    """A message describing the problem."""


class ResourceNotFoundExceptionErrorDict(TypedDict):
    message: str
