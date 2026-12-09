from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AddSourceIdentifierToSubscriptionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AddSourceIdentifierToSubscriptionError:
    def map(self, status_code: int, content: bytes) -> AddSourceIdentifierToSubscriptionErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


add_source_identifier_to_subscription_error_mapper: Final[
    ErrorMapper[AddSourceIdentifierToSubscriptionErrorBody]
] = _AddSourceIdentifierToSubscriptionError()
