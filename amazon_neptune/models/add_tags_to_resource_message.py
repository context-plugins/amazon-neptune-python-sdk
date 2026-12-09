from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class AddTagsToResourceMessage(SdkBaseModel):
    resource_name: str = Field(alias="ResourceName")
    """The Amazon Neptune resource that the tags are added to. This value is an Amazon Resource Name (ARN). For
    information about creating an ARN, see Constructing an Amazon Resource Name (ARN)."""

    tags: list[TagModel] = Field(alias="Tags")
    """The tags to be assigned to the Amazon Neptune resource."""


class AddTagsToResourceMessageDict(TypedDict):
    resource_name: str
    tags: list[TagModelDict]
