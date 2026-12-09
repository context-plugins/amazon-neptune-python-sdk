from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .export_filter_element import ExportFilterElement, ExportFilterElementDict


class ExportFilter(SdkBaseModel):
    vertex_filter: Optional[dict[str, ExportFilterElement]] = Field(default=UNSET, alias="vertexFilter")
    """Used to specify filters on a per-label basis for vertices. This allows you to control which vertex labels and
    properties are included in the export."""

    edge_filter: Optional[dict[str, ExportFilterElement]] = Field(default=UNSET, alias="edgeFilter")
    """Used to specify filters on a per-label basis for edges. This allows you to control which edge labels and
    properties are included in the export."""


class ExportFilterDict(TypedDict):
    vertex_filter: NotRequired[dict[str, ExportFilterElementDict]]
    edge_filter: NotRequired[dict[str, ExportFilterElementDict]]
