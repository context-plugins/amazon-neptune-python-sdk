from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WriteBufferSizeStartIndexRebuildOutput(str, Enum):
    """The WriteBufferSize applied to this rebuild. See the WriteBufferSize enum for possible values."""

    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"

    __str__ = str.__str__


WriteBufferSizeStartIndexRebuildOutputOrStr: TypeAlias = Annotated[
    WriteBufferSizeStartIndexRebuildOutput | str, open_enum_validator(WriteBufferSizeStartIndexRebuildOutput)
]
