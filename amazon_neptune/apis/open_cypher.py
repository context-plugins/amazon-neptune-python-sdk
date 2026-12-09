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
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.cancel_open_cypher_query_error import (
    CancelOpenCypherQueryErrorBody,
    cancel_open_cypher_query_error_mapper,
)
from ..errors.execute_open_cypher_explain_query_error import (
    ExecuteOpenCypherExplainQueryErrorBody,
    execute_open_cypher_explain_query_error_mapper,
)
from ..errors.execute_open_cypher_query_error import (
    ExecuteOpenCypherQueryErrorBody,
    execute_open_cypher_query_error_mapper,
)
from ..errors.get_open_cypher_query_status_error import (
    GetOpenCypherQueryStatusErrorBody,
    get_open_cypher_query_status_error_mapper,
)
from ..errors.list_open_cypher_queries_error import (
    ListOpenCypherQueriesErrorBody,
    list_open_cypher_queries_error_mapper,
)
from ..models.cancel_open_cypher_query_output import CancelOpenCypherQueryOutput
from ..models.execute_open_cypher_explain_query_output import ExecuteOpenCypherExplainQueryOutput
from ..models.execute_open_cypher_query_output import ExecuteOpenCypherQueryOutput
from ..models.get_open_cypher_query_status_output import GetOpenCypherQueryStatusOutput
from ..models.list_open_cypher_queries_output import ListOpenCypherQueriesOutput
from ..models.opencypher_explain_request import OpencypherExplainRequest, OpencypherExplainRequestDict
from ..models.opencypher_request import OpencypherRequest, OpencypherRequestDict
from ..server.server import Server


class OpenCypher:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OpenCypherWithRawResponse(client, server, auth)

    def cancel_open_cypher_query(
        self, query_id: str, *, silent: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> CancelOpenCypherQueryOutput:
        """Cancels a specified openCypher query. See Neptune openCypher status endpoint for more information. When
        invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making
        the request must have a policy attached that allows the neptune-db:CancelQuery IAM action in that cluster.

        Args:
            query_id: The unique ID of the openCypher query to cancel.
            silent: If set to TRUE, causes the cancelation of the openCypher query to happen silently.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException; ConstraintViolationException; IllegalArgumentException;
                InvalidArgumentException; InvalidNumericDataException; InvalidParameterException;
                MissingParameterException; ParsingException; PreconditionsFailedException; UnsupportedOperationException
                ClientTimeoutException ConcurrentModificationException; FailureByQueryException;
                TimeLimitExceededException TooManyRequestsException ``error`` is ``BadRequestException |
                ClientTimeoutException | TooManyRequestsException | ConcurrentModificationException | RawError``."""
        return unwrap(
            self._with_raw_response.cancel_open_cypher_query(query_id, silent=silent, request_options=request_options)
        )

    def execute_open_cypher_explain_query(
        self,
        *,
        body: OpencypherExplainRequest | OpencypherExplainRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ExecuteOpenCypherExplainQueryOutput:
        """Executes an openCypher explain request. See The openCypher explain feature for more information. When
        invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making
        the request must have a policy attached that allows the neptune-db:ReadDataViaQuery IAM action in that cluster.
        Note that the neptune-db:QueryLanguage:OpenCypher IAM condition key can be used in the policy document to
        restrict the use of openCypher queries (see Condition keys available in Neptune IAM data-access policy
        statements).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException; ConstraintViolationException; IllegalArgumentException;
                InvalidArgumentException; InvalidNumericDataException; InvalidParameterException;
                MalformedQueryException; MissingParameterException; ParsingException; PreconditionsFailedException;
                QueryLimitException; QueryTooLargeException; UnsupportedOperationException
                CancelledByMaintenanceException; CancelledByUserException; ConcurrentModificationException;
                FailureByQueryException; MemoryLimitExceededException; QueryLimitExceededException;
                TimeLimitExceededException ClientTimeoutException TooManyRequestsException ``error`` is
                ``BadRequestException | ClientTimeoutException | TooManyRequestsException |
                CancelledByMaintenanceException | RawError``."""
        return unwrap(
            self._with_raw_response.execute_open_cypher_explain_query(body=body, request_options=request_options)
        )

    def execute_open_cypher_query(
        self,
        *,
        body: OpencypherRequest | OpencypherRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ExecuteOpenCypherQueryOutput:
        """Executes an openCypher query. See Accessing the Neptune Graph with openCypher for more information. Neptune
        supports building graph applications using openCypher, which is currently one of the most popular query
        languages among developers working with graph databases. Developers, business analysts, and data scientists like
        openCypher's declarative, SQL-inspired syntax because it provides a familiar structure in which to querying
        property graphs. The openCypher language was originally developed by Neo4j, then open-sourced in 2015 and
        contributed to the openCypher project under an Apache 2 open-source license. Note that when invoking this
        operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must
        have a policy attached that allows one of the following IAM actions in that cluster, depending on the query:
        neptune-db:ReadDataViaQuery neptune-db:WriteDataViaQuery neptune-db:DeleteDataViaQuery Note also that the
        neptune-db:QueryLanguage:OpenCypher IAM condition key can be used in the policy document to restrict the use of
        openCypher queries (see Condition keys available in Neptune IAM data-access policy statements).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException; ConstraintViolationException; IllegalArgumentException;
                InvalidArgumentException; InvalidNumericDataException; InvalidParameterException;
                MalformedQueryException; MissingParameterException; ParsingException; PreconditionsFailedException;
                QueryLimitException; QueryTooLargeException; UnsupportedOperationException
                CancelledByMaintenanceException; CancelledByUserException; ConcurrentModificationException;
                FailureByQueryException; MemoryLimitExceededException; QueryLimitExceededException;
                TimeLimitExceededException ClientTimeoutException TooManyRequestsException ``error`` is
                ``BadRequestException | ClientTimeoutException | TooManyRequestsException |
                CancelledByMaintenanceException | RawError``."""
        return unwrap(self._with_raw_response.execute_open_cypher_query(body=body, request_options=request_options))

    def get_open_cypher_query_status(
        self, query_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetOpenCypherQueryStatusOutput:
        """Retrieves the status of a specified openCypher query. When invoking this operation in a Neptune cluster that
        has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows
        the neptune-db:GetQueryStatus IAM action in that cluster. Note that the neptune-db:QueryLanguage:OpenCypher IAM
        condition key can be used in the policy document to restrict the use of openCypher queries (see Condition keys
        available in Neptune IAM data-access policy statements).

        Args:
            query_id: The unique ID of the openCypher query for which to retrieve the query status.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException; ConstraintViolationException; IllegalArgumentException;
                InvalidArgumentException; InvalidNumericDataException; InvalidParameterException;
                MissingParameterException; ParsingException; PreconditionsFailedException; ReadOnlyViolationException;
                UnsupportedOperationException ClientTimeoutException ConcurrentModificationException;
                FailureByQueryException; TimeLimitExceededException TooManyRequestsException ``error`` is
                ``BadRequestException | NeptuneDbAccessDeniedException | ClientTimeoutException |
                TooManyRequestsException | ConcurrentModificationException | RawError``."""
        return unwrap(self._with_raw_response.get_open_cypher_query_status(query_id, request_options=request_options))

    def list_open_cypher_queries(
        self, *, include_waiting: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ListOpenCypherQueriesOutput:
        """Lists active openCypher queries. See Neptune openCypher status endpoint for more information. When invoking
        this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request
        must have a policy attached that allows the neptune-db:GetQueryStatus IAM action in that cluster. Note that the
        neptune-db:QueryLanguage:OpenCypher IAM condition key can be used in the policy document to restrict the use of
        openCypher queries (see Condition keys available in Neptune IAM data-access policy statements).

        Args:
            include_waiting: When set to TRUE and other parameters are not present, causes status information to be
                returned for waiting queries as well as for running queries.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException; ConstraintViolationException; IllegalArgumentException;
                InvalidArgumentException; InvalidNumericDataException; InvalidParameterException;
                MissingParameterException; ParsingException; PreconditionsFailedException; ReadOnlyViolationException;
                UnsupportedOperationException ClientTimeoutException ConcurrentModificationException;
                FailureByQueryException; TimeLimitExceededException TooManyRequestsException ``error`` is
                ``BadRequestException | NeptuneDbAccessDeniedException | ClientTimeoutException |
                TooManyRequestsException | ConcurrentModificationException | RawError``."""
        return unwrap(
            self._with_raw_response.list_open_cypher_queries(
                include_waiting=include_waiting, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> OpenCypherWithRawResponse:
        return self._with_raw_response


class AsyncOpenCypher:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOpenCypherWithRawResponse(client, server, auth)

    async def cancel_open_cypher_query(
        self, query_id: str, *, silent: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CancelOpenCypherQueryOutput:
        """Cancels a specified openCypher query. See Neptune openCypher status endpoint for more information. When
        invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making
        the request must have a policy attached that allows the neptune-db:CancelQuery IAM action in that cluster.

        Args:
            query_id: The unique ID of the openCypher query to cancel.
            silent: If set to TRUE, causes the cancelation of the openCypher query to happen silently.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException; ConstraintViolationException; IllegalArgumentException;
                InvalidArgumentException; InvalidNumericDataException; InvalidParameterException;
                MissingParameterException; ParsingException; PreconditionsFailedException; UnsupportedOperationException
                ClientTimeoutException ConcurrentModificationException; FailureByQueryException;
                TimeLimitExceededException TooManyRequestsException ``error`` is ``BadRequestException |
                ClientTimeoutException | TooManyRequestsException | ConcurrentModificationException | RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_open_cypher_query(
                query_id, silent=silent, request_options=request_options
            ),
        )

    async def execute_open_cypher_explain_query(
        self,
        *,
        body: OpencypherExplainRequest | OpencypherExplainRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ExecuteOpenCypherExplainQueryOutput:
        """Executes an openCypher explain request. See The openCypher explain feature for more information. When
        invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making
        the request must have a policy attached that allows the neptune-db:ReadDataViaQuery IAM action in that cluster.
        Note that the neptune-db:QueryLanguage:OpenCypher IAM condition key can be used in the policy document to
        restrict the use of openCypher queries (see Condition keys available in Neptune IAM data-access policy
        statements).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException; ConstraintViolationException; IllegalArgumentException;
                InvalidArgumentException; InvalidNumericDataException; InvalidParameterException;
                MalformedQueryException; MissingParameterException; ParsingException; PreconditionsFailedException;
                QueryLimitException; QueryTooLargeException; UnsupportedOperationException
                CancelledByMaintenanceException; CancelledByUserException; ConcurrentModificationException;
                FailureByQueryException; MemoryLimitExceededException; QueryLimitExceededException;
                TimeLimitExceededException ClientTimeoutException TooManyRequestsException ``error`` is
                ``BadRequestException | ClientTimeoutException | TooManyRequestsException |
                CancelledByMaintenanceException | RawError``."""
        return unwrap(
            await self._with_raw_response.execute_open_cypher_explain_query(body=body, request_options=request_options)
        )

    async def execute_open_cypher_query(
        self,
        *,
        body: OpencypherRequest | OpencypherRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ExecuteOpenCypherQueryOutput:
        """Executes an openCypher query. See Accessing the Neptune Graph with openCypher for more information. Neptune
        supports building graph applications using openCypher, which is currently one of the most popular query
        languages among developers working with graph databases. Developers, business analysts, and data scientists like
        openCypher's declarative, SQL-inspired syntax because it provides a familiar structure in which to querying
        property graphs. The openCypher language was originally developed by Neo4j, then open-sourced in 2015 and
        contributed to the openCypher project under an Apache 2 open-source license. Note that when invoking this
        operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must
        have a policy attached that allows one of the following IAM actions in that cluster, depending on the query:
        neptune-db:ReadDataViaQuery neptune-db:WriteDataViaQuery neptune-db:DeleteDataViaQuery Note also that the
        neptune-db:QueryLanguage:OpenCypher IAM condition key can be used in the policy document to restrict the use of
        openCypher queries (see Condition keys available in Neptune IAM data-access policy statements).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException; ConstraintViolationException; IllegalArgumentException;
                InvalidArgumentException; InvalidNumericDataException; InvalidParameterException;
                MalformedQueryException; MissingParameterException; ParsingException; PreconditionsFailedException;
                QueryLimitException; QueryTooLargeException; UnsupportedOperationException
                CancelledByMaintenanceException; CancelledByUserException; ConcurrentModificationException;
                FailureByQueryException; MemoryLimitExceededException; QueryLimitExceededException;
                TimeLimitExceededException ClientTimeoutException TooManyRequestsException ``error`` is
                ``BadRequestException | ClientTimeoutException | TooManyRequestsException |
                CancelledByMaintenanceException | RawError``."""
        return unwrap(
            await self._with_raw_response.execute_open_cypher_query(body=body, request_options=request_options)
        )

    async def get_open_cypher_query_status(
        self, query_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetOpenCypherQueryStatusOutput:
        """Retrieves the status of a specified openCypher query. When invoking this operation in a Neptune cluster that
        has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows
        the neptune-db:GetQueryStatus IAM action in that cluster. Note that the neptune-db:QueryLanguage:OpenCypher IAM
        condition key can be used in the policy document to restrict the use of openCypher queries (see Condition keys
        available in Neptune IAM data-access policy statements).

        Args:
            query_id: The unique ID of the openCypher query for which to retrieve the query status.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException; ConstraintViolationException; IllegalArgumentException;
                InvalidArgumentException; InvalidNumericDataException; InvalidParameterException;
                MissingParameterException; ParsingException; PreconditionsFailedException; ReadOnlyViolationException;
                UnsupportedOperationException ClientTimeoutException ConcurrentModificationException;
                FailureByQueryException; TimeLimitExceededException TooManyRequestsException ``error`` is
                ``BadRequestException | NeptuneDbAccessDeniedException | ClientTimeoutException |
                TooManyRequestsException | ConcurrentModificationException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_open_cypher_query_status(query_id, request_options=request_options)
        )

    async def list_open_cypher_queries(
        self, *, include_waiting: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ListOpenCypherQueriesOutput:
        """Lists active openCypher queries. See Neptune openCypher status endpoint for more information. When invoking
        this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request
        must have a policy attached that allows the neptune-db:GetQueryStatus IAM action in that cluster. Note that the
        neptune-db:QueryLanguage:OpenCypher IAM condition key can be used in the policy document to restrict the use of
        openCypher queries (see Condition keys available in Neptune IAM data-access policy statements).

        Args:
            include_waiting: When set to TRUE and other parameters are not present, causes status information to be
                returned for waiting queries as well as for running queries.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException; ConstraintViolationException; IllegalArgumentException;
                InvalidArgumentException; InvalidNumericDataException; InvalidParameterException;
                MissingParameterException; ParsingException; PreconditionsFailedException; ReadOnlyViolationException;
                UnsupportedOperationException ClientTimeoutException ConcurrentModificationException;
                FailureByQueryException; TimeLimitExceededException TooManyRequestsException ``error`` is
                ``BadRequestException | NeptuneDbAccessDeniedException | ClientTimeoutException |
                TooManyRequestsException | ConcurrentModificationException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_open_cypher_queries(
                include_waiting=include_waiting, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOpenCypherWithRawResponse:
        return self._with_raw_response


class OpenCypherWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_open_cypher_query(
        self, query_id: str, *, silent: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CancelOpenCypherQueryOutput, CancelOpenCypherQueryErrorBody]:
        """Cancels a specified openCypher query. See Neptune openCypher status endpoint for more information. When
        invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making
        the request must have a policy attached that allows the neptune-db:CancelQuery IAM action in that cluster.

        Args:
            query_id: The unique ID of the openCypher query to cancel.
            silent: If set to TRUE, causes the cancelation of the openCypher query to happen silently.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_neptune_open_cypher_api("/opencypher/status/{queryId}"),
            path_params=[param[str]("queryId", query_id)],
            query_params=[param[bool | None]("silent", silent)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CancelOpenCypherQueryOutput],
            error_mapper=cancel_open_cypher_query_error_mapper,
            request_options=request_options,
        )

    def execute_open_cypher_explain_query(
        self,
        *,
        body: OpencypherExplainRequest | OpencypherExplainRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ExecuteOpenCypherExplainQueryOutput, ExecuteOpenCypherExplainQueryErrorBody]:
        """Executes an openCypher explain request. See The openCypher explain feature for more information. When
        invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making
        the request must have a policy attached that allows the neptune-db:ReadDataViaQuery IAM action in that cluster.
        Note that the neptune-db:QueryLanguage:OpenCypher IAM condition key can be used in the policy document to
        restrict the use of openCypher queries (see Condition keys available in Neptune IAM data-access policy
        statements).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_neptune_open_cypher_api("/opencypher/explain"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OpencypherExplainRequest | OpencypherExplainRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ExecuteOpenCypherExplainQueryOutput],
            error_mapper=execute_open_cypher_explain_query_error_mapper,
            request_options=request_options,
        )

    def execute_open_cypher_query(
        self,
        *,
        body: OpencypherRequest | OpencypherRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ExecuteOpenCypherQueryOutput, ExecuteOpenCypherQueryErrorBody]:
        """Executes an openCypher query. See Accessing the Neptune Graph with openCypher for more information. Neptune
        supports building graph applications using openCypher, which is currently one of the most popular query
        languages among developers working with graph databases. Developers, business analysts, and data scientists like
        openCypher's declarative, SQL-inspired syntax because it provides a familiar structure in which to querying
        property graphs. The openCypher language was originally developed by Neo4j, then open-sourced in 2015 and
        contributed to the openCypher project under an Apache 2 open-source license. Note that when invoking this
        operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must
        have a policy attached that allows one of the following IAM actions in that cluster, depending on the query:
        neptune-db:ReadDataViaQuery neptune-db:WriteDataViaQuery neptune-db:DeleteDataViaQuery Note also that the
        neptune-db:QueryLanguage:OpenCypher IAM condition key can be used in the policy document to restrict the use of
        openCypher queries (see Condition keys available in Neptune IAM data-access policy statements).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_neptune_open_cypher_api("/opencypher"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OpencypherRequest | OpencypherRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ExecuteOpenCypherQueryOutput],
            error_mapper=execute_open_cypher_query_error_mapper,
            request_options=request_options,
        )

    def get_open_cypher_query_status(
        self, query_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetOpenCypherQueryStatusOutput, GetOpenCypherQueryStatusErrorBody]:
        """Retrieves the status of a specified openCypher query. When invoking this operation in a Neptune cluster that
        has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows
        the neptune-db:GetQueryStatus IAM action in that cluster. Note that the neptune-db:QueryLanguage:OpenCypher IAM
        condition key can be used in the policy document to restrict the use of openCypher queries (see Condition keys
        available in Neptune IAM data-access policy statements).

        Args:
            query_id: The unique ID of the openCypher query for which to retrieve the query status.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_neptune_open_cypher_api("/opencypher/status/{queryId}"),
            path_params=[param[str]("queryId", query_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetOpenCypherQueryStatusOutput],
            error_mapper=get_open_cypher_query_status_error_mapper,
            request_options=request_options,
        )

    def list_open_cypher_queries(
        self, *, include_waiting: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ListOpenCypherQueriesOutput, ListOpenCypherQueriesErrorBody]:
        """Lists active openCypher queries. See Neptune openCypher status endpoint for more information. When invoking
        this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request
        must have a policy attached that allows the neptune-db:GetQueryStatus IAM action in that cluster. Note that the
        neptune-db:QueryLanguage:OpenCypher IAM condition key can be used in the policy document to restrict the use of
        openCypher queries (see Condition keys available in Neptune IAM data-access policy statements).

        Args:
            include_waiting: When set to TRUE and other parameters are not present, causes status information to be
                returned for waiting queries as well as for running queries.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_neptune_open_cypher_api("/opencypher/status"),
            query_params=[param[bool | None]("includeWaiting", include_waiting)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListOpenCypherQueriesOutput],
            error_mapper=list_open_cypher_queries_error_mapper,
            request_options=request_options,
        )


class AsyncOpenCypherWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_open_cypher_query(
        self, query_id: str, *, silent: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CancelOpenCypherQueryOutput, CancelOpenCypherQueryErrorBody]:
        """Cancels a specified openCypher query. See Neptune openCypher status endpoint for more information. When
        invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making
        the request must have a policy attached that allows the neptune-db:CancelQuery IAM action in that cluster.

        Args:
            query_id: The unique ID of the openCypher query to cancel.
            silent: If set to TRUE, causes the cancelation of the openCypher query to happen silently.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_neptune_open_cypher_api("/opencypher/status/{queryId}"),
            path_params=[param[str]("queryId", query_id)],
            query_params=[param[bool | None]("silent", silent)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CancelOpenCypherQueryOutput],
            error_mapper=cancel_open_cypher_query_error_mapper,
            request_options=request_options,
        )

    async def execute_open_cypher_explain_query(
        self,
        *,
        body: OpencypherExplainRequest | OpencypherExplainRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ExecuteOpenCypherExplainQueryOutput, ExecuteOpenCypherExplainQueryErrorBody]:
        """Executes an openCypher explain request. See The openCypher explain feature for more information. When
        invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making
        the request must have a policy attached that allows the neptune-db:ReadDataViaQuery IAM action in that cluster.
        Note that the neptune-db:QueryLanguage:OpenCypher IAM condition key can be used in the policy document to
        restrict the use of openCypher queries (see Condition keys available in Neptune IAM data-access policy
        statements).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_neptune_open_cypher_api("/opencypher/explain"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OpencypherExplainRequest | OpencypherExplainRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ExecuteOpenCypherExplainQueryOutput],
            error_mapper=execute_open_cypher_explain_query_error_mapper,
            request_options=request_options,
        )

    async def execute_open_cypher_query(
        self,
        *,
        body: OpencypherRequest | OpencypherRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ExecuteOpenCypherQueryOutput, ExecuteOpenCypherQueryErrorBody]:
        """Executes an openCypher query. See Accessing the Neptune Graph with openCypher for more information. Neptune
        supports building graph applications using openCypher, which is currently one of the most popular query
        languages among developers working with graph databases. Developers, business analysts, and data scientists like
        openCypher's declarative, SQL-inspired syntax because it provides a familiar structure in which to querying
        property graphs. The openCypher language was originally developed by Neo4j, then open-sourced in 2015 and
        contributed to the openCypher project under an Apache 2 open-source license. Note that when invoking this
        operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must
        have a policy attached that allows one of the following IAM actions in that cluster, depending on the query:
        neptune-db:ReadDataViaQuery neptune-db:WriteDataViaQuery neptune-db:DeleteDataViaQuery Note also that the
        neptune-db:QueryLanguage:OpenCypher IAM condition key can be used in the policy document to restrict the use of
        openCypher queries (see Condition keys available in Neptune IAM data-access policy statements).

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_neptune_open_cypher_api("/opencypher"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[OpencypherRequest | OpencypherRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ExecuteOpenCypherQueryOutput],
            error_mapper=execute_open_cypher_query_error_mapper,
            request_options=request_options,
        )

    async def get_open_cypher_query_status(
        self, query_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetOpenCypherQueryStatusOutput, GetOpenCypherQueryStatusErrorBody]:
        """Retrieves the status of a specified openCypher query. When invoking this operation in a Neptune cluster that
        has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows
        the neptune-db:GetQueryStatus IAM action in that cluster. Note that the neptune-db:QueryLanguage:OpenCypher IAM
        condition key can be used in the policy document to restrict the use of openCypher queries (see Condition keys
        available in Neptune IAM data-access policy statements).

        Args:
            query_id: The unique ID of the openCypher query for which to retrieve the query status.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_neptune_open_cypher_api("/opencypher/status/{queryId}"),
            path_params=[param[str]("queryId", query_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetOpenCypherQueryStatusOutput],
            error_mapper=get_open_cypher_query_status_error_mapper,
            request_options=request_options,
        )

    async def list_open_cypher_queries(
        self, *, include_waiting: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ListOpenCypherQueriesOutput, ListOpenCypherQueriesErrorBody]:
        """Lists active openCypher queries. See Neptune openCypher status endpoint for more information. When invoking
        this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request
        must have a policy attached that allows the neptune-db:GetQueryStatus IAM action in that cluster. Note that the
        neptune-db:QueryLanguage:OpenCypher IAM condition key can be used in the policy document to restrict the use of
        openCypher queries (see Condition keys available in Neptune IAM data-access policy statements).

        Args:
            include_waiting: When set to TRUE and other parameters are not present, causes status information to be
                returned for waiting queries as well as for running queries.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_neptune_open_cypher_api("/opencypher/status"),
            query_params=[param[bool | None]("includeWaiting", include_waiting)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListOpenCypherQueriesOutput],
            error_mapper=list_open_cypher_queries_error_mapper,
            request_options=request_options,
        )
