from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ModifyDbClusterParameterGroupErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ModifyDbClusterParameterGroupError:
    def map(self, status_code: int, content: bytes) -> ModifyDbClusterParameterGroupErrorBody:
        match status_code:
            case 400 | 404:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


modify_db_cluster_parameter_group_error_mapper: Final[
    ErrorMapper[ModifyDbClusterParameterGroupErrorBody]
] = _ModifyDbClusterParameterGroupError()
