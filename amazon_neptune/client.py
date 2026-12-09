from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.amazon_neptune_management_api import AmazonNeptuneManagementApi
from .apis.db_cluster_endpoint_api import DbClusterEndpointApi
from .apis.db_cluster_parameter_group_api import DbClusterParameterGroupApi
from .apis.db_parameter_group_api import DbParameterGroupApi
from .apis.event_subscription_api import EventSubscriptionApi
from .apis.exporttasks import Exporttasks
from .apis.open_cypher import OpenCypher
from .apis.operations import Operations
from .apis.storage import Storage
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonNeptuneClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AmazonNeptuneClient(BaseAmazonNeptuneClient[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
        sigv4_neptune_graph: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonNeptuneClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_NEPTUNE_SIGV4", "").strip() or None
        if sigv4_neptune_graph is None:
            sigv4_neptune_graph = os.environ.get("AMAZON_NEPTUNE_SIGV4_NEPTUNE_GRAPH", "").strip() or None
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4"),
            sigv4_neptune_graph=(
                ApiKeyHeaderScheme("Authorization", sigv4_neptune_graph)
                if sigv4_neptune_graph is not None
                else UnconfiguredAuthScheme("sigv4_neptune_graph")
            ),
        )

    @cached_property
    def amazon_neptune_management_api(self) -> AmazonNeptuneManagementApi:
        return AmazonNeptuneManagementApi(self._raw_client, self._server, self._auth)

    @cached_property
    def db_cluster_endpoint_api(self) -> DbClusterEndpointApi:
        return DbClusterEndpointApi(self._raw_client, self._server, self._auth)

    @cached_property
    def db_cluster_parameter_group_api(self) -> DbClusterParameterGroupApi:
        return DbClusterParameterGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def db_parameter_group_api(self) -> DbParameterGroupApi:
        return DbParameterGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def event_subscription_api(self) -> EventSubscriptionApi:
        return EventSubscriptionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def exporttasks(self) -> Exporttasks:
        return Exporttasks(self._raw_client, self._server, self._auth)

    @cached_property
    def open_cypher(self) -> OpenCypher:
        return OpenCypher(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def storage(self) -> Storage:
        return Storage(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonNeptuneClient
