from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CancelOpenCypherQueryOutput(SdkBaseModel):
    status: Optional[str] = UNSET
    """The cancellation status of the openCypher query."""

    payload: Optional[bool] = UNSET
    """The cancelation payload for the openCypher query."""


class CancelOpenCypherQueryOutputDict(TypedDict):
    status: NotRequired[str]
    payload: NotRequired[bool]
