from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    form_body,
    param,
    unwrap,
)
from ..errors.create_db_cluster_endpoint_error import (
    CreateDbClusterEndpointErrorBody,
    create_db_cluster_endpoint_error_mapper,
)
from ..errors.delete_db_cluster_endpoint_error import (
    DeleteDbClusterEndpointErrorBody,
    delete_db_cluster_endpoint_error_mapper,
)
from ..errors.describe_db_cluster_endpoints_error import (
    DescribeDbClusterEndpointsErrorBody,
    describe_db_cluster_endpoints_error_mapper,
)
from ..errors.modify_db_cluster_endpoint_error import (
    ModifyDbClusterEndpointErrorBody,
    modify_db_cluster_endpoint_error_mapper,
)
from ..models.action_create_db_cluster_endpoint_request import (
    ActionCreateDbClusterEndpointRequest,
    ActionCreateDbClusterEndpointRequestDict,
)
from ..models.action_delete_db_cluster_endpoint_request import (
    ActionDeleteDbClusterEndpointRequest,
    ActionDeleteDbClusterEndpointRequestDict,
)
from ..models.action_describe_db_cluster_endpoints_request import (
    ActionDescribeDbClusterEndpointsRequest,
    ActionDescribeDbClusterEndpointsRequestDict,
)
from ..models.action_modify_db_cluster_endpoint_request import (
    ActionModifyDbClusterEndpointRequest,
    ActionModifyDbClusterEndpointRequestDict,
)
from ..server.server import Server


class DbClusterEndpointApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DbClusterEndpointApiWithRawResponse(client, server, auth)

    def create_db_cluster_endpoint(
        self,
        body: ActionCreateDbClusterEndpointRequest | ActionCreateDbClusterEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new custom endpoint and associates it with an Amazon Neptune DB cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterEndpointAlreadyExistsFault; InvalidDBClusterStateFault; InvalidDBInstanceStateFault
                DBClusterEndpointQuotaExceededFault DBClusterNotFoundFault; DBInstanceNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_db_cluster_endpoint(body, request_options=request_options))

    def delete_db_cluster_endpoint(
        self,
        body: ActionDeleteDbClusterEndpointRequest | ActionDeleteDbClusterEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a custom endpoint and removes it from an Amazon Neptune DB cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterEndpointNotFoundFault; InvalidDBClusterEndpointStateFault; InvalidDBClusterStateFault
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_db_cluster_endpoint(body, request_options=request_options))

    def describe_db_cluster_endpoints(
        self,
        body: ActionDescribeDbClusterEndpointsRequest | ActionDescribeDbClusterEndpointsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about endpoints for an Amazon Neptune DB cluster. This operation can also return
        information for Amazon RDS clusters and Amazon DocDB clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_db_cluster_endpoints(body, request_options=request_options))

    def modify_db_cluster_endpoint(
        self,
        body: ActionModifyDbClusterEndpointRequest | ActionModifyDbClusterEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the properties of an endpoint in an Amazon Neptune DB cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterEndpointNotFoundFault; InvalidDBClusterEndpointStateFault; InvalidDBClusterStateFault;
                InvalidDBInstanceStateFault DBInstanceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_db_cluster_endpoint(body, request_options=request_options))

    @property
    def with_raw_response(self) -> DbClusterEndpointApiWithRawResponse:
        return self._with_raw_response


class AsyncDbClusterEndpointApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDbClusterEndpointApiWithRawResponse(client, server, auth)

    async def create_db_cluster_endpoint(
        self,
        body: ActionCreateDbClusterEndpointRequest | ActionCreateDbClusterEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new custom endpoint and associates it with an Amazon Neptune DB cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterEndpointAlreadyExistsFault; InvalidDBClusterStateFault; InvalidDBInstanceStateFault
                DBClusterEndpointQuotaExceededFault DBClusterNotFoundFault; DBInstanceNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.create_db_cluster_endpoint(body, request_options=request_options))

    async def delete_db_cluster_endpoint(
        self,
        body: ActionDeleteDbClusterEndpointRequest | ActionDeleteDbClusterEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a custom endpoint and removes it from an Amazon Neptune DB cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterEndpointNotFoundFault; InvalidDBClusterEndpointStateFault; InvalidDBClusterStateFault
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_db_cluster_endpoint(body, request_options=request_options))

    async def describe_db_cluster_endpoints(
        self,
        body: ActionDescribeDbClusterEndpointsRequest | ActionDescribeDbClusterEndpointsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about endpoints for an Amazon Neptune DB cluster. This operation can also return
        information for Amazon RDS clusters and Amazon DocDB clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_db_cluster_endpoints(body, request_options=request_options)
        )

    async def modify_db_cluster_endpoint(
        self,
        body: ActionModifyDbClusterEndpointRequest | ActionModifyDbClusterEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the properties of an endpoint in an Amazon Neptune DB cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterEndpointNotFoundFault; InvalidDBClusterEndpointStateFault; InvalidDBClusterStateFault;
                InvalidDBInstanceStateFault DBInstanceNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_db_cluster_endpoint(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDbClusterEndpointApiWithRawResponse:
        return self._with_raw_response


class DbClusterEndpointApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_db_cluster_endpoint(
        self,
        body: ActionCreateDbClusterEndpointRequest | ActionCreateDbClusterEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDbClusterEndpointErrorBody]:
        """Creates a new custom endpoint and associates it with an Amazon Neptune DB cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateDBClusterEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateDbClusterEndpointRequest | ActionCreateDbClusterEndpointRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_db_cluster_endpoint_error_mapper,
            request_options=request_options,
        )

    def delete_db_cluster_endpoint(
        self,
        body: ActionDeleteDbClusterEndpointRequest | ActionDeleteDbClusterEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDbClusterEndpointErrorBody]:
        """Deletes a custom endpoint and removes it from an Amazon Neptune DB cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteDBClusterEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteDbClusterEndpointRequest | ActionDeleteDbClusterEndpointRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_db_cluster_endpoint_error_mapper,
            request_options=request_options,
        )

    def describe_db_cluster_endpoints(
        self,
        body: ActionDescribeDbClusterEndpointsRequest | ActionDescribeDbClusterEndpointsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDbClusterEndpointsErrorBody]:
        """Returns information about endpoints for an Amazon Neptune DB cluster. This operation can also return
        information for Amazon RDS clusters and Amazon DocDB clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBClusterEndpoints"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeDbClusterEndpointsRequest | ActionDescribeDbClusterEndpointsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_db_cluster_endpoints_error_mapper,
            request_options=request_options,
        )

    def modify_db_cluster_endpoint(
        self,
        body: ActionModifyDbClusterEndpointRequest | ActionModifyDbClusterEndpointRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyDbClusterEndpointErrorBody]:
        """Modifies the properties of an endpoint in an Amazon Neptune DB cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyDBClusterEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyDbClusterEndpointRequest | ActionModifyDbClusterEndpointRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_db_cluster_endpoint_error_mapper,
            request_options=request_options,
        )


class AsyncDbClusterEndpointApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_db_cluster_endpoint(
        self,
        body: ActionCreateDbClusterEndpointRequest | ActionCreateDbClusterEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDbClusterEndpointErrorBody]:
        """Creates a new custom endpoint and associates it with an Amazon Neptune DB cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateDBClusterEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateDbClusterEndpointRequest | ActionCreateDbClusterEndpointRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_db_cluster_endpoint_error_mapper,
            request_options=request_options,
        )

    async def delete_db_cluster_endpoint(
        self,
        body: ActionDeleteDbClusterEndpointRequest | ActionDeleteDbClusterEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDbClusterEndpointErrorBody]:
        """Deletes a custom endpoint and removes it from an Amazon Neptune DB cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteDBClusterEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteDbClusterEndpointRequest | ActionDeleteDbClusterEndpointRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_db_cluster_endpoint_error_mapper,
            request_options=request_options,
        )

    async def describe_db_cluster_endpoints(
        self,
        body: ActionDescribeDbClusterEndpointsRequest | ActionDescribeDbClusterEndpointsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDbClusterEndpointsErrorBody]:
        """Returns information about endpoints for an Amazon Neptune DB cluster. This operation can also return
        information for Amazon RDS clusters and Amazon DocDB clusters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBClusterEndpoints"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeDbClusterEndpointsRequest | ActionDescribeDbClusterEndpointsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_db_cluster_endpoints_error_mapper,
            request_options=request_options,
        )

    async def modify_db_cluster_endpoint(
        self,
        body: ActionModifyDbClusterEndpointRequest | ActionModifyDbClusterEndpointRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyDbClusterEndpointErrorBody]:
        """Modifies the properties of an endpoint in an Amazon Neptune DB cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyDBClusterEndpoint"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyDbClusterEndpointRequest | ActionModifyDbClusterEndpointRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_db_cluster_endpoint_error_mapper,
            request_options=request_options,
        )
