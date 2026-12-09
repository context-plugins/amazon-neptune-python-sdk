from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

RemoveSourceIdentifierFromSubscriptionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _RemoveSourceIdentifierFromSubscriptionError:
    def map(self, status_code: int, content: bytes) -> RemoveSourceIdentifierFromSubscriptionErrorBody:
        match status_code:
            case 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


remove_source_identifier_from_subscription_error_mapper: Final[
    ErrorMapper[RemoveSourceIdentifierFromSubscriptionErrorBody]
] = _RemoveSourceIdentifierFromSubscriptionError()
