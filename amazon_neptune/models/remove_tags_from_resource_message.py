from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RemoveTagsFromResourceMessage(SdkBaseModel):
    resource_name: str = Field(alias="ResourceName")
    """The Amazon Neptune resource that the tags are removed from. This value is an Amazon Resource Name (ARN). For
    information about creating an ARN, see Constructing an Amazon Resource Name (ARN)."""

    tag_keys: list[str] = Field(alias="TagKeys")
    """The tag key (name) of the tag to be removed."""


class RemoveTagsFromResourceMessageDict(TypedDict):
    resource_name: str
    tag_keys: list[str]
