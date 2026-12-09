from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonNeptuneStorageApi(str, Enum):
    """The current status of the rebuild operation. See RebuildStatus for possible values: PREPARING, REBUILDING,
    COMPLETED, FAILED, CANCELLING or CANCELLED."""

    PREPARING = "PREPARING"
    REBUILDING = "REBUILDING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"
    CANCELLING = "CANCELLING"

    __str__ = str.__str__


StatusAmazonNeptuneStorageApiOrStr: TypeAlias = Annotated[
    StatusAmazonNeptuneStorageApi | str, open_enum_validator(StatusAmazonNeptuneStorageApi)
]
