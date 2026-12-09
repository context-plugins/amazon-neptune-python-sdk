from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantLfgxnf(str, Enum):
    """The current status of the export task."""

    INITIALIZING = "INITIALIZING"
    EXPORTING = "EXPORTING"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    CANCELLING = "CANCELLING"
    CANCELLED = "CANCELLED"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusVariantLfgxnfOrStr: TypeAlias = Annotated[StatusVariantLfgxnf | str, open_enum_validator(StatusVariantLfgxnf)]
