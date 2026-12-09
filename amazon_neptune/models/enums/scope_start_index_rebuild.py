from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScopeStartIndexRebuild(str, Enum):
    ALL = "ALL"
    QUADS = "QUADS"
    DICTIONARIES = "DICTIONARIES"

    __str__ = str.__str__


ScopeStartIndexRebuildOrStr: TypeAlias = Annotated[
    ScopeStartIndexRebuild | str, open_enum_validator(ScopeStartIndexRebuild)
]
