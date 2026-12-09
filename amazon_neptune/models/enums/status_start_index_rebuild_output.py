from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusStartIndexRebuildOutput(str, Enum):
    """The current status of the rebuild operation. See RebuildStatus for possible values."""

    PREPARING = "PREPARING"
    REBUILDING = "REBUILDING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"
    CANCELLING = "CANCELLING"

    __str__ = str.__str__


StatusStartIndexRebuildOutputOrStr: TypeAlias = Annotated[
    StatusStartIndexRebuildOutput | str, open_enum_validator(StatusStartIndexRebuildOutput)
]
