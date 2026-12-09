from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Filter(SdkBaseModel):
    name: str = Field(alias="Name")
    """This parameter is not currently supported."""

    values: list[str] = Field(alias="Values")
    """This parameter is not currently supported."""


class FilterDict(TypedDict):
    name: str
    values: list[str]
