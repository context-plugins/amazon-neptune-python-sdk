from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FormatVariantVurjyk(str, Enum):
    """The format of the export task."""

    PARQUET = "PARQUET"
    CSV = "CSV"

    __str__ = str.__str__


FormatVariantVurjykOrStr: TypeAlias = Annotated[FormatVariantVurjyk | str, open_enum_validator(FormatVariantVurjyk)]
