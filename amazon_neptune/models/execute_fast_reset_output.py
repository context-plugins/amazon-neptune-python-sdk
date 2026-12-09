from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fast_reset_token import FastResetToken, FastResetTokenDict


class ExecuteFastResetOutput(SdkBaseModel):
    status: str
    """The status is only returned for the performDatabaseReset action, and indicates whether or not the fast reset
    rquest is accepted."""

    payload: Optional[FastResetToken] = UNSET


class ExecuteFastResetOutputDict(TypedDict):
    status: str
    payload: NotRequired[FastResetTokenDict]
