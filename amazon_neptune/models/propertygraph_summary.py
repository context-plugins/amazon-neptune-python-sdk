from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .neptune_db_edge_structure import NeptuneDbEdgeStructure, NeptuneDbEdgeStructureDict
from .neptune_db_node_structure import NeptuneDbNodeStructure, NeptuneDbNodeStructureDict


class PropertygraphSummary(SdkBaseModel):
    num_nodes: Optional[int] = Field(default=UNSET, alias="numNodes")
    """The number of nodes in the graph."""

    num_edges: Optional[int] = Field(default=UNSET, alias="numEdges")
    """The number of edges in the graph."""

    num_node_labels: Optional[int] = Field(default=UNSET, alias="numNodeLabels")
    """The number of distinct node labels in the graph."""

    num_edge_labels: Optional[int] = Field(default=UNSET, alias="numEdgeLabels")
    """The number of distinct edge labels in the graph."""

    node_labels: Optional[list[str]] = Field(default=UNSET, alias="nodeLabels")
    """A list of the distinct node labels in the graph."""

    edge_labels: Optional[list[str]] = Field(default=UNSET, alias="edgeLabels")
    """A list of the distinct edge labels in the graph."""

    num_node_properties: Optional[int] = Field(default=UNSET, alias="numNodeProperties")
    """A list of the distinct node properties in the graph, along with the count of nodes where each property is
    used."""

    num_edge_properties: Optional[int] = Field(default=UNSET, alias="numEdgeProperties")
    """The number of distinct edge properties in the graph."""

    node_properties: Optional[list[int]] = Field(default=UNSET, alias="nodeProperties")
    """The number of distinct node properties in the graph."""

    edge_properties: Optional[list[int]] = Field(default=UNSET, alias="edgeProperties")
    """A list of the distinct edge properties in the graph, along with the count of edges where each property is
    used."""

    total_node_property_values: Optional[int] = Field(default=UNSET, alias="totalNodePropertyValues")
    """The total number of usages of all node properties."""

    total_edge_property_values: Optional[int] = Field(default=UNSET, alias="totalEdgePropertyValues")
    """The total number of usages of all edge properties."""

    node_structures: Optional[list[NeptuneDbNodeStructure]] = Field(default=UNSET, alias="nodeStructures")
    """This field is only present when the requested mode is DETAILED. It contains a list of node structures."""

    edge_structures: Optional[list[NeptuneDbEdgeStructure]] = Field(default=UNSET, alias="edgeStructures")
    """This field is only present when the requested mode is DETAILED. It contains a list of edge structures."""


class PropertygraphSummaryDict(TypedDict):
    num_nodes: NotRequired[int]
    num_edges: NotRequired[int]
    num_node_labels: NotRequired[int]
    num_edge_labels: NotRequired[int]
    node_labels: NotRequired[list[str]]
    edge_labels: NotRequired[list[str]]
    num_node_properties: NotRequired[int]
    num_edge_properties: NotRequired[int]
    node_properties: NotRequired[list[int]]
    edge_properties: NotRequired[list[int]]
    total_node_property_values: NotRequired[int]
    total_edge_property_values: NotRequired[int]
    node_structures: NotRequired[list[NeptuneDbNodeStructureDict]]
    edge_structures: NotRequired[list[NeptuneDbEdgeStructureDict]]
