from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NeptuneDbEdgeStructure(SdkBaseModel):
    count: Optional[int] = UNSET
    """The number of edges that have this specific structure."""

    edge_properties: Optional[list[str]] = Field(default=UNSET, alias="edgeProperties")
    """A list of edge properties present in this specific structure."""


class NeptuneDbEdgeStructureDict(TypedDict):
    count: NotRequired[int]
    edge_properties: NotRequired[list[str]]
