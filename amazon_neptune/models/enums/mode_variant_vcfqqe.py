from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModeVariantVcfqqe(str, Enum):
    BASIC = "basic"
    DETAILED = "detailed"

    __str__ = str.__str__


ModeVariantVcfqqeOrStr: TypeAlias = Annotated[ModeVariantVcfqqe | str, open_enum_validator(ModeVariantVcfqqe)]
