from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .quads_info import QuadsInfo, QuadsInfoDict


class QuadsIndexesInfo(SdkBaseModel):
    rdf: Optional[QuadsInfo] = Field(default=UNSET, alias="RDF")
    pg: Optional[QuadsInfo] = Field(default=UNSET, alias="PG")


class QuadsIndexesInfoDict(TypedDict):
    rdf: NotRequired[QuadsInfoDict]
    pg: NotRequired[QuadsInfoDict]
