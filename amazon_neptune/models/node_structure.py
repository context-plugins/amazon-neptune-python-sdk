from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NodeStructure(SdkBaseModel):
    count: Optional[int] = UNSET
    """The number of instances of this node."""

    node_properties: Optional[list[str]] = Field(default=UNSET, alias="nodeProperties")
    """Properties associated with this node."""

    distinct_outgoing_edge_labels: Optional[list[str]] = Field(default=UNSET, alias="distinctOutgoingEdgeLabels")
    """The outgoing edge labels associated with this node."""


class NodeStructureDict(TypedDict):
    count: NotRequired[int]
    node_properties: NotRequired[list[str]]
    distinct_outgoing_edge_labels: NotRequired[list[str]]
