from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionListTagsForResourceRequest(SdkBaseModel):
    action: Literal["ListTagsForResource"] = Field(default="ListTagsForResource", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    resource_name: str = Field(alias="ResourceName")
    """The Amazon Neptune resource with tags to be listed. This value is an Amazon Resource Name (ARN). For information
    about creating an ARN, see Constructing an Amazon Resource Name (ARN)."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """This parameter is not currently supported."""


class ActionListTagsForResourceRequestDict(TypedDict):
    action: Literal["ListTagsForResource"]
    version: Literal["2014-10-31"]
    resource_name: str
    filters: NotRequired[list[FilterDict]]
