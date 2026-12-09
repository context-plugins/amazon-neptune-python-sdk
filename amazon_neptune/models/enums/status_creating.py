from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCreating(str, Enum):
    """The status of the graph."""

    CREATING = "CREATING"
    AVAILABLE = "AVAILABLE"
    DELETING = "DELETING"
    RESETTING = "RESETTING"
    UPDATING = "UPDATING"
    SNAPSHOTTING = "SNAPSHOTTING"
    FAILED = "FAILED"
    IMPORTING = "IMPORTING"
    STARTING = "STARTING"
    STOPPING = "STOPPING"
    STOPPED = "STOPPED"

    __str__ = str.__str__


StatusCreatingOrStr: TypeAlias = Annotated[StatusCreating | str, open_enum_validator(StatusCreating)]
