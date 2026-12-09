from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateDbClusterParameterGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateDbClusterParameterGroupError:
    def map(self, status_code: int, content: bytes) -> CreateDbClusterParameterGroupErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_db_cluster_parameter_group_error_mapper: Final[
    ErrorMapper[CreateDbClusterParameterGroupErrorBody]
] = _CreateDbClusterParameterGroupError()
