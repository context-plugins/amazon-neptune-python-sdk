from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ExecuteOpenCypherExplainQueryOutput(SdkBaseModel):
    results: str
    """A text blob containing the openCypher explain results."""


class ExecuteOpenCypherExplainQueryOutputDict(TypedDict):
    results: str
