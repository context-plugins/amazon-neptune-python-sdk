from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MultiValueHandling(str, Enum):
    """Specifies how to handle properties that have multiple values. Can be either TO_LIST to export all values as a
    list, or PICK_FIRST to export the first value encountered. If not specified, the default value is PICK_FIRST."""

    TO_LIST = "TO_LIST"
    PICK_FIRST = "PICK_FIRST"

    __str__ = str.__str__


MultiValueHandlingOrStr: TypeAlias = Annotated[MultiValueHandling | str, open_enum_validator(MultiValueHandling)]
