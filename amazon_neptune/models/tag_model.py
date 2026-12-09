from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TagModel(SdkBaseModel):
    key: Optional[str] = Field(default=UNSET, alias="Key")
    r"""A key is the required name of the tag. The string value can be from 1 to 128 Unicode characters in length and
    can't be prefixed with aws: or rds:. The string can only contain the set of Unicode letters, digits, white-space,
    '_', '.', '/', '=', '+', '-' (Java regex: "^([\\p{L}\\p{Z}\\p{N}_.:/=+\\-]*)$")."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    r"""A value is the optional value of the tag. The string value can be from 1 to 256 Unicode characters in length and
    can't be prefixed with aws: or rds:. The string can only contain the set of Unicode letters, digits, white-space,
    '_', '.', '/', '=', '+', '-' (Java regex: "^([\\p{L}\\p{Z}\\p{N}_.:/=+\\-]*)$")."""


class TagModelDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]
