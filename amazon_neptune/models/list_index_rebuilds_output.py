from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ListIndexRebuildsOutput(SdkBaseModel):
    rebuild_ids: list[str] = Field(alias="rebuildIds")
    """A list of unique identifiers for index rebuild operations. Use each ID with the GetIndexRebuildStatus operation
    to retrieve detailed status information."""


class ListIndexRebuildsOutputDict(TypedDict):
    rebuild_ids: list[str]
