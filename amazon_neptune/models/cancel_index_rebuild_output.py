from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_amazon_neptune_operations_api import StatusAmazonNeptuneOperationsApiOrStr
from .enums.write_buffer_size import WriteBufferSizeOrStr


class CancelIndexRebuildOutput(SdkBaseModel):
    status: StatusAmazonNeptuneOperationsApiOrStr
    """The status of the cancellation request."""

    concurrency: int
    """The concurrency of the rebuild being cancelled, echoed from the original StartIndexRebuild request."""

    write_buffer_size: WriteBufferSizeOrStr = Field(alias="writeBufferSize")
    """The WriteBufferSize of the rebuild being cancelled, echoed from the original StartIndexRebuild request."""


class CancelIndexRebuildOutputDict(TypedDict):
    status: StatusAmazonNeptuneOperationsApiOrStr
    concurrency: int
    write_buffer_size: WriteBufferSizeOrStr
