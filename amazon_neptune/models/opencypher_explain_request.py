from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.explain_mode import ExplainModeOrStr


class OpencypherExplainRequest(SdkBaseModel):
    open_cypher_query: str = Field(alias="openCypherQuery")
    """The openCypher query string."""

    parameters: Optional[str] = UNSET
    """The openCypher query parameters."""

    explain_mode: ExplainModeOrStr = Field(alias="explainMode")
    """The openCypher explain mode. Can be one of: static, dynamic, or details."""


class OpencypherExplainRequestDict(TypedDict):
    open_cypher_query: str
    parameters: NotRequired[str]
    explain_mode: ExplainModeOrStr
