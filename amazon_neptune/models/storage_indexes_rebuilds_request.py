from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StorageIndexesRebuildsRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you don't
    specify a client token, the SDK automatically generates one."""


class StorageIndexesRebuildsRequestDict(TypedDict):
    client_token: NotRequired[str]
