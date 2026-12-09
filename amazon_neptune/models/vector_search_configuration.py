from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class VectorSearchConfiguration(SdkBaseModel):
    dimension: int
    """The number of dimensions."""


class VectorSearchConfigurationDict(TypedDict):
    dimension: int
