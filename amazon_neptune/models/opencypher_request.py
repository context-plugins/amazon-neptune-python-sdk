from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OpencypherRequest(SdkBaseModel):
    open_cypher_query: str = Field(alias="openCypherQuery")
    """The openCypher query string to be executed."""

    parameters: Optional[str] = UNSET
    """The openCypher query parameters for query execution. See Examples of openCypher parameterized queries for more
    information."""


class OpencypherRequestDict(TypedDict):
    open_cypher_query: str
    parameters: NotRequired[str]
