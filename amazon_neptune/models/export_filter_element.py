from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .export_filter_property_attributes import ExportFilterPropertyAttributes, ExportFilterPropertyAttributesDict


class ExportFilterElement(SdkBaseModel):
    properties: Optional[dict[str, ExportFilterPropertyAttributes]] = UNSET
    """Each property is defined by a key-value pair, where the key is the desired output property name (e.g. "name"),
    and the value is an object."""


class ExportFilterElementDict(TypedDict):
    properties: NotRequired[dict[str, ExportFilterPropertyAttributesDict]]
