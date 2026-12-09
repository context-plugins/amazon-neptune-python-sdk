from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ParquetTypeVariantVtecyg(str, Enum):
    """The parquet type of the export task."""

    COLUMNAR = "COLUMNAR"

    __str__ = str.__str__


ParquetTypeVariantVtecygOrStr: TypeAlias = Annotated[
    ParquetTypeVariantVtecyg | str, open_enum_validator(ParquetTypeVariantVtecyg)
]
