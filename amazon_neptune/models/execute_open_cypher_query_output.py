from __future__ import annotations

from typing import Any

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ExecuteOpenCypherQueryOutput(SdkBaseModel):
    results: dict[str, Any]
    """The openCypherquery results."""


class ExecuteOpenCypherQueryOutputDict(TypedDict):
    results: dict[str, Any]
