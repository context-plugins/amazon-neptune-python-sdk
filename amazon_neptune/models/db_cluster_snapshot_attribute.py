from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DbClusterSnapshotAttribute(SdkBaseModel):
    attribute_name: Optional[str] = Field(default=UNSET, alias="AttributeName")
    """The name of the manual DB cluster snapshot attribute. The attribute named restore refers to the list of Amazon
    accounts that have permission to copy or restore the manual DB cluster snapshot. For more information, see the
    ModifyDBClusterSnapshotAttribute API action."""

    attribute_values: Optional[list[str]] = Field(default=UNSET, alias="AttributeValues")
    """The value(s) for the manual DB cluster snapshot attribute. If the AttributeName field is set to restore, then
    this element returns a list of IDs of the Amazon accounts that are authorized to copy or restore the manual DB
    cluster snapshot. If a value of all is in the list, then the manual DB cluster snapshot is public and available for
    any Amazon account to copy or restore."""


class DbClusterSnapshotAttributeDict(TypedDict):
    attribute_name: NotRequired[str]
    attribute_values: NotRequired[list[str]]
