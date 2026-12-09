from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .engine_defaults import EngineDefaults, EngineDefaultsDict


class DescribeEngineDefaultClusterParametersResult(SdkBaseModel):
    engine_defaults: Optional[EngineDefaults] = Field(default=UNSET, alias="EngineDefaults")


class DescribeEngineDefaultClusterParametersResultDict(TypedDict):
    engine_defaults: NotRequired[EngineDefaultsDict]
