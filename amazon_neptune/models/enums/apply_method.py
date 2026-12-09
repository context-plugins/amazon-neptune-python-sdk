from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ApplyMethod(str, Enum):
    """Indicates when to apply parameter updates."""

    IMMEDIATE = "immediate"
    PENDING_REBOOT = "pending-reboot"

    __str__ = str.__str__


ApplyMethodOrStr: TypeAlias = Annotated[ApplyMethod | str, open_enum_validator(ApplyMethod)]
