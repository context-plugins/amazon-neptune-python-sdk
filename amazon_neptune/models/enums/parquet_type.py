from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ParquetType(str, Enum):
    """The parquet type of the cancelled export task."""

    COLUMNAR = "COLUMNAR"

    __str__ = str.__str__


ParquetTypeOrStr: TypeAlias = Annotated[ParquetType | str, open_enum_validator(ParquetType)]
