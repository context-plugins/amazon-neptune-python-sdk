from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionRemoveTagsFromResourceRequest(SdkBaseModel):
    action: Literal["RemoveTagsFromResource"] = Field(default="RemoveTagsFromResource", alias="Action")
    version: Literal["2014-10-31"] = Field(default="2014-10-31", alias="Version")
    resource_name: str = Field(alias="ResourceName")
    """The Amazon Neptune resource that the tags are removed from. This value is an Amazon Resource Name (ARN). For
    information about creating an ARN, see Constructing an Amazon Resource Name (ARN)."""

    tag_keys: list[str] = Field(alias="TagKeys")
    """The tag key (name) of the tag to be removed."""


class ActionRemoveTagsFromResourceRequestDict(TypedDict):
    action: Literal["RemoveTagsFromResource"]
    version: Literal["2014-10-31"]
    resource_name: str
    tag_keys: list[str]
