from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusFailoverState(str, Enum):
    """The current status of the global cluster. Possible values are as follows: pending  The service received a
    request to switch over or fail over the global cluster. The global cluster's primary DB cluster and the specified
    secondary DB cluster are being verified before the operation starts. failing-over  Neptune is promoting the chosen
    secondary Neptune DB cluster to become the new primary DB cluster to fail over the global cluster. cancelling  The
    request to switch over or fail over the global cluster was cancelled and the primary Neptune DB cluster and the
    selected secondary Neptune DB clust"""

    PENDING = "pending"
    FAILING_OVER = "failing-over"
    CANCELLING = "cancelling"

    __str__ = str.__str__


StatusFailoverStateOrStr: TypeAlias = Annotated[StatusFailoverState | str, open_enum_validator(StatusFailoverState)]
