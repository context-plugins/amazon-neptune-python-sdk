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
from ..errors.cancel_export_task_error import CancelExportTaskErrorBody, cancel_export_task_error_mapper
from ..errors.get_export_task_error import GetExportTaskErrorBody, get_export_task_error_mapper
from ..errors.list_export_tasks_error import ListExportTasksErrorBody, list_export_tasks_error_mapper
from ..errors.start_export_task_error import StartExportTaskErrorBody, start_export_task_error_mapper
from ..models.cancel_export_task_output import CancelExportTaskOutput
from ..models.exporttasks_request import ExporttasksRequest, ExporttasksRequestDict
from ..models.get_export_task_output import GetExportTaskOutput
from ..models.list_export_tasks_output import ListExportTasksOutput
from ..models.start_export_task_output import StartExportTaskOutput
from ..server.server import Server


class Exporttasks:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ExporttasksWithRawResponse(client, server, auth)

    def cancel_export_task(
        self, task_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> CancelExportTaskOutput:
        """Cancel the specified export task.

        Args:
            task_identifier: The unique identifier of the export task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationExceptionAmazonNeptuneExporttasksApi |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.cancel_export_task(task_identifier, request_options=request_options))

    def get_export_task(
        self, task_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetExportTaskOutput:
        """Retrieves a specified export task.

        Args:
            task_identifier: The unique identifier of the export task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationExceptionAmazonNeptuneExporttasksApi | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_export_task(task_identifier, request_options=request_options))

    def list_export_tasks(
        self,
        *,
        graph_identifier: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListExportTasksOutput:
        """Retrieves a list of export tasks.

        Args:
            graph_identifier: The unique identifier of the Neptune Analytics graph.
            next_token: Pagination token used to paginate input.
            max_results: The maximum number of export tasks to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationExceptionAmazonNeptuneExporttasksApi | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_export_tasks(
                graph_identifier=graph_identifier,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def start_export_task(
        self,
        *,
        body: ExporttasksRequest | ExporttasksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartExportTaskOutput:
        """Export data from an existing Neptune Analytics graph to Amazon S3. The graph state should be AVAILABLE.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationExceptionAmazonNeptuneExporttasksApi |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.start_export_task(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ExporttasksWithRawResponse:
        return self._with_raw_response


class AsyncExporttasks:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncExporttasksWithRawResponse(client, server, auth)

    async def cancel_export_task(
        self, task_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CancelExportTaskOutput:
        """Cancel the specified export task.

        Args:
            task_identifier: The unique identifier of the export task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationExceptionAmazonNeptuneExporttasksApi |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.cancel_export_task(task_identifier, request_options=request_options)
        )

    async def get_export_task(
        self, task_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetExportTaskOutput:
        """Retrieves a specified export task.

        Args:
            task_identifier: The unique identifier of the export task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationExceptionAmazonNeptuneExporttasksApi | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_export_task(task_identifier, request_options=request_options))

    async def list_export_tasks(
        self,
        *,
        graph_identifier: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListExportTasksOutput:
        """Retrieves a list of export tasks.

        Args:
            graph_identifier: The unique identifier of the Neptune Analytics graph.
            next_token: Pagination token used to paginate input.
            max_results: The maximum number of export tasks to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationExceptionAmazonNeptuneExporttasksApi | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_export_tasks(
                graph_identifier=graph_identifier,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def start_export_task(
        self,
        *,
        body: ExporttasksRequest | ExporttasksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartExportTaskOutput:
        """Export data from an existing Neptune Analytics graph to Amazon S3. The graph state should be AVAILABLE.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationExceptionAmazonNeptuneExporttasksApi |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.start_export_task(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncExporttasksWithRawResponse:
        return self._with_raw_response


class ExporttasksWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cancel_export_task(
        self, task_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CancelExportTaskOutput, CancelExportTaskErrorBody]:
        """Cancel the specified export task.

        Args:
            task_identifier: The unique identifier of the export task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/exporttasks/{taskIdentifier}"),
            path_params=[param[str]("taskIdentifier", task_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CancelExportTaskOutput],
            error_mapper=cancel_export_task_error_mapper,
            request_options=request_options,
        )

    def get_export_task(
        self, task_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetExportTaskOutput, GetExportTaskErrorBody]:
        """Retrieves a specified export task.

        Args:
            task_identifier: The unique identifier of the export task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/exporttasks/{taskIdentifier}"),
            path_params=[param[str]("taskIdentifier", task_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetExportTaskOutput],
            error_mapper=get_export_task_error_mapper,
            request_options=request_options,
        )

    def list_export_tasks(
        self,
        *,
        graph_identifier: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListExportTasksOutput, ListExportTasksErrorBody]:
        """Retrieves a list of export tasks.

        Args:
            graph_identifier: The unique identifier of the Neptune Analytics graph.
            next_token: Pagination token used to paginate input.
            max_results: The maximum number of export tasks to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/exporttasks"),
            query_params=[
                param[str | None]("graphIdentifier", graph_identifier),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListExportTasksOutput],
            error_mapper=list_export_tasks_error_mapper,
            request_options=request_options,
        )

    def start_export_task(
        self,
        *,
        body: ExporttasksRequest | ExporttasksRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartExportTaskOutput, StartExportTaskErrorBody]:
        """Export data from an existing Neptune Analytics graph to Amazon S3. The graph state should be AVAILABLE.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/exporttasks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ExporttasksRequest | ExporttasksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartExportTaskOutput],
            error_mapper=start_export_task_error_mapper,
            request_options=request_options,
        )


class AsyncExporttasksWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cancel_export_task(
        self, task_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CancelExportTaskOutput, CancelExportTaskErrorBody]:
        """Cancel the specified export task.

        Args:
            task_identifier: The unique identifier of the export task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/exporttasks/{taskIdentifier}"),
            path_params=[param[str]("taskIdentifier", task_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CancelExportTaskOutput],
            error_mapper=cancel_export_task_error_mapper,
            request_options=request_options,
        )

    async def get_export_task(
        self, task_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetExportTaskOutput, GetExportTaskErrorBody]:
        """Retrieves a specified export task.

        Args:
            task_identifier: The unique identifier of the export task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/exporttasks/{taskIdentifier}"),
            path_params=[param[str]("taskIdentifier", task_identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetExportTaskOutput],
            error_mapper=get_export_task_error_mapper,
            request_options=request_options,
        )

    async def list_export_tasks(
        self,
        *,
        graph_identifier: str | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListExportTasksOutput, ListExportTasksErrorBody]:
        """Retrieves a list of export tasks.

        Args:
            graph_identifier: The unique identifier of the Neptune Analytics graph.
            next_token: Pagination token used to paginate input.
            max_results: The maximum number of export tasks to return.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/exporttasks"),
            query_params=[
                param[str | None]("graphIdentifier", graph_identifier),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListExportTasksOutput],
            error_mapper=list_export_tasks_error_mapper,
            request_options=request_options,
        )

    async def start_export_task(
        self,
        *,
        body: ExporttasksRequest | ExporttasksRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartExportTaskOutput, StartExportTaskErrorBody]:
        """Export data from an existing Neptune Analytics graph to Amazon S3. The graph state should be AVAILABLE.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/exporttasks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ExporttasksRequest | ExporttasksRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartExportTaskOutput],
            error_mapper=start_export_task_error_mapper,
            request_options=request_options,
        )
