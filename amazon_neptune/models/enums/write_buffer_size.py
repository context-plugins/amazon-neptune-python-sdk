from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WriteBufferSize(str, Enum):
    """The WriteBufferSize of the rebuild being cancelled, echoed from the original StartIndexRebuild request."""

    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"

    __str__ = str.__str__


WriteBufferSizeOrStr: TypeAlias = Annotated[WriteBufferSize | str, open_enum_validator(WriteBufferSize)]
