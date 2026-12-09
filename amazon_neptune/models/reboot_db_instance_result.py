from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .db_instance import DbInstance, DbInstanceDict


class RebootDbInstanceResult(SdkBaseModel):
    db_instance: Optional[DbInstance] = Field(default=UNSET, alias="DBInstance")


class RebootDbInstanceResultDict(TypedDict):
    db_instance: NotRequired[DbInstanceDict]
