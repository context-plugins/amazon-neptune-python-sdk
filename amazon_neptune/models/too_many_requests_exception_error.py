from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TooManyRequestsExceptionError(SdkBaseModel):
    detailed_message: str = Field(alias="detailedMessage")
    """A detailed message describing the problem."""

    request_id: str = Field(alias="requestId")
    """The ID of the request that could not be processed for this reason."""

    code: str
    """The HTTP status code returned with the exception."""


class TooManyRequestsExceptionErrorDict(TypedDict):
    detailed_message: str
    request_id: str
    code: str
