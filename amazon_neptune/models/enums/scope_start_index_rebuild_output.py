from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScopeStartIndexRebuildOutput(str, Enum):
    """The scope of the rebuild operation that was requested. See Scope for possible values: ALL, QUADS, or
    DICTIONARIES."""

    ALL = "ALL"
    QUADS = "QUADS"
    DICTIONARIES = "DICTIONARIES"

    __str__ = str.__str__


ScopeStartIndexRebuildOutputOrStr: TypeAlias = Annotated[
    ScopeStartIndexRebuildOutput | str, open_enum_validator(ScopeStartIndexRebuildOutput)
]
