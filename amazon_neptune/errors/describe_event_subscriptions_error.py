from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeEventSubscriptionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeEventSubscriptionsError:
    def map(self, status_code: int, content: bytes) -> DescribeEventSubscriptionsErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_event_subscriptions_error_mapper: Final[
    ErrorMapper[DescribeEventSubscriptionsErrorBody]
] = _DescribeEventSubscriptionsError()
