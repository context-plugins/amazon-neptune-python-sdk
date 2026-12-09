from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbClusterEndpointAlreadyExistsFault(SdkBaseModel):
    message: Optional[str] = UNSET
    """A message describing the details of the problem."""


class DbClusterEndpointAlreadyExistsFaultDict(TypedDict):
    message: NotRequired[str]
