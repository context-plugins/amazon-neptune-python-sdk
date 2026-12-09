from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.amazon_neptune_management_api import AsyncAmazonNeptuneManagementApi
from .apis.db_cluster_endpoint_api import AsyncDbClusterEndpointApi
from .apis.db_cluster_parameter_group_api import AsyncDbClusterParameterGroupApi
from .apis.db_parameter_group_api import AsyncDbParameterGroupApi
from .apis.event_subscription_api import AsyncEventSubscriptionApi
from .apis.exporttasks import AsyncExporttasks
from .apis.open_cypher import AsyncOpenCypher
from .apis.operations import AsyncOperations
from .apis.storage import AsyncStorage
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonNeptuneClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncAmazonNeptuneClient(BaseAmazonNeptuneClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
        sigv4_neptune_graph: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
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
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
            sigv4_neptune_graph=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4_neptune_graph)
                if sigv4_neptune_graph is not None
                else UnconfiguredAuthScheme("sigv4_neptune_graph")
            ),
        )

    @cached_property
    def amazon_neptune_management_api(self) -> AsyncAmazonNeptuneManagementApi:
        return AsyncAmazonNeptuneManagementApi(self._raw_client, self._server, self._auth)

    @cached_property
    def db_cluster_endpoint_api(self) -> AsyncDbClusterEndpointApi:
        return AsyncDbClusterEndpointApi(self._raw_client, self._server, self._auth)

    @cached_property
    def db_cluster_parameter_group_api(self) -> AsyncDbClusterParameterGroupApi:
        return AsyncDbClusterParameterGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def db_parameter_group_api(self) -> AsyncDbParameterGroupApi:
        return AsyncDbParameterGroupApi(self._raw_client, self._server, self._auth)

    @cached_property
    def event_subscription_api(self) -> AsyncEventSubscriptionApi:
        return AsyncEventSubscriptionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def exporttasks(self) -> AsyncExporttasks:
        return AsyncExporttasks(self._raw_client, self._server, self._auth)

    @cached_property
    def open_cypher(self) -> AsyncOpenCypher:
        return AsyncOpenCypher(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def storage(self) -> AsyncStorage:
        return AsyncStorage(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonNeptuneClient
