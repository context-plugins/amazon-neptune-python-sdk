from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.apply_method import ApplyMethodOrStr


class Parameter(SdkBaseModel):
    parameter_name: Optional[str] = Field(default=UNSET, alias="ParameterName")
    """Specifies the name of the parameter."""

    parameter_value: Optional[str] = Field(default=UNSET, alias="ParameterValue")
    """Specifies the value of the parameter."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Provides a description of the parameter."""

    source: Optional[str] = Field(default=UNSET, alias="Source")
    """Indicates the source of the parameter value."""

    apply_type: Optional[str] = Field(default=UNSET, alias="ApplyType")
    """Specifies the engine specific parameters type."""

    data_type: Optional[str] = Field(default=UNSET, alias="DataType")
    """Specifies the valid data type for the parameter."""

    allowed_values: Optional[str] = Field(default=UNSET, alias="AllowedValues")
    """Specifies the valid range of values for the parameter."""

    is_modifiable: Optional[bool] = Field(default=UNSET, alias="IsModifiable")
    """Indicates whether (true) or not (false) the parameter can be modified. Some parameters have security or
    operational implications that prevent them from being changed."""

    minimum_engine_version: Optional[str] = Field(default=UNSET, alias="MinimumEngineVersion")
    """The earliest engine version to which the parameter can apply."""

    apply_method: Optional[ApplyMethodOrStr] = Field(default=UNSET, alias="ApplyMethod")
    """Indicates when to apply parameter updates."""


class ParameterDict(TypedDict):
    parameter_name: NotRequired[str]
    parameter_value: NotRequired[str]
    description: NotRequired[str]
    source: NotRequired[str]
    apply_type: NotRequired[str]
    data_type: NotRequired[str]
    allowed_values: NotRequired[str]
    is_modifiable: NotRequired[bool]
    minimum_engine_version: NotRequired[str]
    apply_method: NotRequired[ApplyMethodOrStr]
