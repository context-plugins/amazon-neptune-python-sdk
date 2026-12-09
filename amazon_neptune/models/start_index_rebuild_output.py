from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.scope_start_index_rebuild_output import ScopeStartIndexRebuildOutputOrStr
from .enums.status_start_index_rebuild_output import StatusStartIndexRebuildOutputOrStr
from .enums.write_buffer_size_start_index_rebuild_output import WriteBufferSizeStartIndexRebuildOutputOrStr


class StartIndexRebuildOutput(SdkBaseModel):
    status: StatusStartIndexRebuildOutputOrStr
    """The current status of the rebuild operation. See RebuildStatus for possible values."""

    rebuild_id: str = Field(alias="rebuildId")
    """The unique identifier for the index rebuild job. Use this ID with the GetIndexRebuildStatus operation to check
    the progress of the rebuild."""

    scope: ScopeStartIndexRebuildOutputOrStr
    """The scope of the rebuild operation that was requested. See Scope for possible values: ALL, QUADS, or
    DICTIONARIES."""

    concurrency: int
    """The effective concurrency used for this rebuild. This is the value supplied in the request, capped at the number
    of vCPUs on the writer instance."""

    write_buffer_size: WriteBufferSizeStartIndexRebuildOutputOrStr = Field(alias="writeBufferSize")
    """The WriteBufferSize applied to this rebuild. See the WriteBufferSize enum for possible values."""


class StartIndexRebuildOutputDict(TypedDict):
    status: StatusStartIndexRebuildOutputOrStr
    rebuild_id: str
    scope: ScopeStartIndexRebuildOutputOrStr
    concurrency: int
    write_buffer_size: WriteBufferSizeStartIndexRebuildOutputOrStr
