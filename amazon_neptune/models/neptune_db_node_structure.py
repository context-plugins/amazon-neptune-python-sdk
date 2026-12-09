from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NeptuneDbNodeStructure(SdkBaseModel):
    count: Optional[int] = UNSET
    """Number of nodes that have this specific structure."""

    node_properties: Optional[list[str]] = Field(default=UNSET, alias="nodeProperties")
    """A list of the node properties present in this specific structure."""

    distinct_outgoing_edge_labels: Optional[list[str]] = Field(default=UNSET, alias="distinctOutgoingEdgeLabels")
    """A list of distinct outgoing edge labels present in this specific structure."""


class NeptuneDbNodeStructureDict(TypedDict):
    count: NotRequired[int]
    node_properties: NotRequired[list[str]]
    distinct_outgoing_edge_labels: NotRequired[list[str]]
