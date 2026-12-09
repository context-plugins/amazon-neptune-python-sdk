from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonNeptuneOperationsApi(str, Enum):
    """The status of the cancellation request."""

    PREPARING = "PREPARING"
    REBUILDING = "REBUILDING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"
    CANCELLING = "CANCELLING"

    __str__ = str.__str__


StatusAmazonNeptuneOperationsApiOrStr: TypeAlias = Annotated[
    StatusAmazonNeptuneOperationsApi | str, open_enum_validator(StatusAmazonNeptuneOperationsApi)
]
