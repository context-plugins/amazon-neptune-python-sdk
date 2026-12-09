from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ResetDbClusterParameterGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ResetDbClusterParameterGroupError:
    def map(self, status_code: int, content: bytes) -> ResetDbClusterParameterGroupErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


reset_db_cluster_parameter_group_error_mapper: Final[
    ErrorMapper[ResetDbClusterParameterGroupErrorBody]
] = _ResetDbClusterParameterGroupError()
