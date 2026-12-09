from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonAmazonNeptuneExporttasksApi(str, Enum):
    """The reason for the conflict exception."""

    CONCURRENT_MODIFICATION = "CONCURRENT_MODIFICATION"

    __str__ = str.__str__


ReasonAmazonNeptuneExporttasksApiOrStr: TypeAlias = Annotated[
    ReasonAmazonNeptuneExporttasksApi | str, open_enum_validator(ReasonAmazonNeptuneExporttasksApi)
]
