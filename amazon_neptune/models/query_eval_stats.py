from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class QueryEvalStats(SdkBaseModel):
    waited: Optional[int] = UNSET
    """Indicates how long the query waited, in milliseconds."""

    elapsed: Optional[int] = UNSET
    """The number of milliseconds the query has been running so far."""

    cancelled: Optional[bool] = UNSET
    """Set to TRUE if the query was cancelled, or FALSE otherwise."""

    subqueries: Optional[dict[str, Any]] = UNSET
    """The number of subqueries in this query."""


class QueryEvalStatsDict(TypedDict):
    waited: NotRequired[int]
    elapsed: NotRequired[int]
    cancelled: NotRequired[bool]
    subqueries: NotRequired[dict[str, Any]]
