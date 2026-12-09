from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonConstraintviolation(str, Enum):
    """The reason that the resource could not be validated."""

    CONSTRAINT_VIOLATION = "CONSTRAINT_VIOLATION"
    ILLEGAL_ARGUMENT = "ILLEGAL_ARGUMENT"
    MALFORMED_QUERY = "MALFORMED_QUERY"
    QUERY_CANCELLED = "QUERY_CANCELLED"
    QUERY_TOO_LARGE = "QUERY_TOO_LARGE"
    UNSUPPORTED_OPERATION = "UNSUPPORTED_OPERATION"
    BAD_REQUEST = "BAD_REQUEST"

    __str__ = str.__str__


ReasonConstraintviolationOrStr: TypeAlias = Annotated[
    ReasonConstraintviolation | str, open_enum_validator(ReasonConstraintviolation)
]
