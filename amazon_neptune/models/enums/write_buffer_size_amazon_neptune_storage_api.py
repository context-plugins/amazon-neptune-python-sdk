from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WriteBufferSizeAmazonNeptuneStorageApi(str, Enum):
    """The WriteBufferSize in effect for this rebuild, as echoed from the original StartIndexRebuild request."""

    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"

    __str__ = str.__str__


WriteBufferSizeAmazonNeptuneStorageApiOrStr: TypeAlias = Annotated[
    WriteBufferSizeAmazonNeptuneStorageApi | str, open_enum_validator(WriteBufferSizeAmazonNeptuneStorageApi)
]
