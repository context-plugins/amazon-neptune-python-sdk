from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ListTagsForResourceMessage(SdkBaseModel):
    resource_name: str = Field(alias="ResourceName")
    """The Amazon Neptune resource with tags to be listed. This value is an Amazon Resource Name (ARN). For information
    about creating an ARN, see Constructing an Amazon Resource Name (ARN)."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """This parameter is not currently supported."""


class ListTagsForResourceMessageDict(TypedDict):
    resource_name: str
    filters: NotRequired[list[FilterDict]]
