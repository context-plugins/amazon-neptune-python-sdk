from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionAddTagsToResourceRequest(SdkBaseModel):
    action: Literal["AddTagsToResource"] = Field(default="AddTagsToResource", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    resource_name: str = Field(alias="ResourceName")
    """The Amazon Neptune resource that the tags are added to. This value is an Amazon Resource Name (ARN). For
    information about creating an ARN, see Constructing an Amazon Resource Name (ARN)."""

    tags: list[TagModel] = Field(alias="Tags")
    """The tags to be assigned to the Amazon Neptune resource."""


class ActionAddTagsToResourceRequestDict(TypedDict):
    action: Literal["AddTagsToResource"]
    version: Literal["2014-10-31"]
    resource_name: str
    tags: list[TagModelDict]
