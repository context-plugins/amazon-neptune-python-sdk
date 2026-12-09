from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .valid_storage_options import ValidStorageOptions, ValidStorageOptionsDict


class ValidDbInstanceModificationsMessage(SdkBaseModel):
    storage: Optional[list[ValidStorageOptions]] = Field(default=UNSET, alias="Storage")
    """Valid storage options for your DB instance."""


class ValidDbInstanceModificationsMessageDict(TypedDict):
    storage: NotRequired[list[ValidStorageOptionsDict]]
