from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.multi_value_handling import MultiValueHandlingOrStr


class ExportFilterPropertyAttributes(SdkBaseModel):
    output_type: Optional[str] = Field(default=UNSET, alias="outputType")
    """Specifies the data type to use for the property in the exported data (e.g. "String", "Int", "Float"). If a type
    is not provided, the export process will determine the type. If a given property is present as multiple types (e.g.
    one vertex has "height" stored as a double, and another edge has it stored as a string), the type will be of Any
    type, otherwise, it will be the type of the property as present in vertices."""

    source_property_name: Optional[str] = Field(default=UNSET, alias="sourcePropertyName")
    """The name of the property as it exists in the original graph data. If not provided, it is assumed that the key
    matches the desired sourcePropertyName."""

    multi_value_handling: Optional[MultiValueHandlingOrStr] = Field(default=UNSET, alias="multiValueHandling")
    """Specifies how to handle properties that have multiple values. Can be either TO_LIST to export all values as a
    list, or PICK_FIRST to export the first value encountered. If not specified, the default value is PICK_FIRST."""


class ExportFilterPropertyAttributesDict(TypedDict):
    output_type: NotRequired[str]
    source_property_name: NotRequired[str]
    multi_value_handling: NotRequired[MultiValueHandlingOrStr]
