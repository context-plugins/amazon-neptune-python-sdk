from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTagsForResourceOutput(SdkBaseModel):
    tags: Optional[dict[str, str]] = UNSET
    """The list of metadata tags associated with the resource."""


class ListTagsForResourceOutputDict(TypedDict):
    tags: NotRequired[dict[str, str]]
