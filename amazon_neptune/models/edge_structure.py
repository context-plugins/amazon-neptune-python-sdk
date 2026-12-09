from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EdgeStructure(SdkBaseModel):
    count: Optional[int] = UNSET
    """The number of instances of the edge in the graph."""

    edge_properties: Optional[list[str]] = Field(default=UNSET, alias="edgeProperties")
    """A list of the properties associated with the edge."""


class EdgeStructureDict(TypedDict):
    count: NotRequired[int]
    edge_properties: NotRequired[list[str]]
