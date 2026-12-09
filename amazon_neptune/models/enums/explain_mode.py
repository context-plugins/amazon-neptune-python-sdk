from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExplainMode(str, Enum):
    """The openCypher explain mode. Can be one of: static, dynamic, or details."""

    STATIC = "static"
    DYNAMIC = "dynamic"
    DETAILS = "details"

    __str__ = str.__str__


ExplainModeOrStr: TypeAlias = Annotated[ExplainMode | str, open_enum_validator(ExplainMode)]
