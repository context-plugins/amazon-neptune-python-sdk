from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SubjectStructure(SdkBaseModel):
    count: Optional[int] = UNSET
    """Number of occurrences of this specific structure."""

    predicates: Optional[list[str]] = UNSET
    """A list of predicates present in this specific structure."""


class SubjectStructureDict(TypedDict):
    count: NotRequired[int]
    predicates: NotRequired[list[str]]
