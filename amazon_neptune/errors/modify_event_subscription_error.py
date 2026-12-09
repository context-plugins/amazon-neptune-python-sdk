from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyEventSubscriptionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyEventSubscriptionError:
    def map(self, status_code: int, content: bytes) -> ModifyEventSubscriptionErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_event_subscription_error_mapper: Final[
    ErrorMapper[ModifyEventSubscriptionErrorBody]
] = _ModifyEventSubscriptionError()
