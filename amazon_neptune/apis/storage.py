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
from ..errors.get_index_rebuild_status_error import (
    GetIndexRebuildStatusErrorBody,
    get_index_rebuild_status_error_mapper,
)
from ..errors.get_storage_info_error import GetStorageInfoErrorBody, get_storage_info_error_mapper
from ..errors.list_index_rebuilds_error import ListIndexRebuildsErrorBody, list_index_rebuilds_error_mapper
from ..errors.start_index_rebuild_error import StartIndexRebuildErrorBody, start_index_rebuild_error_mapper
from ..models.enums.scope_start_index_rebuild import ScopeStartIndexRebuildOrStr
from ..models.enums.write_buffer_size_start_index_rebuild import WriteBufferSizeStartIndexRebuildOrStr
from ..models.get_index_rebuild_status_output import GetIndexRebuildStatusOutput
from ..models.get_storage_output import GetStorageOutput
from ..models.list_index_rebuilds_output import ListIndexRebuildsOutput
from ..models.start_index_rebuild_output import StartIndexRebuildOutput
from ..models.storage_indexes_rebuilds_request import StorageIndexesRebuildsRequest, StorageIndexesRebuildsRequestDict
from ..server.server import Server


class Storage:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StorageWithRawResponse(client, server, auth)

    def get_index_rebuild_status(
        self, rebuild_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetIndexRebuildStatusOutput:
        """Retrieves the status of an index rebuild operation. When invoking this operation in a Neptune cluster that
        has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows
        the neptune-db:GetIndexRebuildStatus IAM action in that cluster.

        Args:
            rebuild_id: The unique identifier of the index rebuild job returned by the StartIndexRebuild operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientTimeoutException ConstraintViolationException;
                IllegalArgumentException; InvalidArgumentException; InvalidParameterException;
                PreconditionsFailedException; UnsupportedOperationException; ValidationException
                InternalFailureException MethodNotAllowedException TooManyRequestsException ``error`` is
                ``ConstraintViolationException | NeptuneDbAccessDeniedException | MethodNotAllowedException |
                ClientTimeoutException | TooManyRequestsException | InternalFailureException | RawError``."""
        return unwrap(self._with_raw_response.get_index_rebuild_status(rebuild_id, request_options=request_options))

    def get_storage_info(self, *, request_options: RequestOptionsOrDict | None = None) -> GetStorageOutput:
        """Retrieves storage information for the Neptune database instance, including approximate total storage used and
        per-category size and entry counts. Storage categories include: Quad indexes - the indexes that store graph
        data, for both RDF (SPARQL) and Property Graph (Gremlin/openCypher) models. Dictionaries - the term
        dictionaries, including total dictionary storage and the portion used by blob (large value) entries. Undo logs -
        the undo logs, reported as a total size and the number of entries in the undo log list. Streams - the change-log
        streams. Schema - the schema. DFE statistics - the DFE engine statistics. System metadata - internal system
        metadata. When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or
        role making the request must have a policy attached that allows the neptune-db:GetStorageInfo IAM action in that
        cluster.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientTimeoutException ConstraintViolationException;
                IllegalArgumentException; InvalidArgumentException; InvalidParameterException;
                PreconditionsFailedException; UnsupportedOperationException InternalFailureException;
                ServerShutdownException MethodNotAllowedException TooManyRequestsException ``error`` is
                ``ConstraintViolationException | NeptuneDbAccessDeniedException | MethodNotAllowedException |
                ClientTimeoutException | TooManyRequestsException | InternalFailureException | RawError``."""
        return unwrap(self._with_raw_response.get_storage_info(request_options=request_options))

    def list_index_rebuilds(self, *, request_options: RequestOptionsOrDict | None = None) -> ListIndexRebuildsOutput:
        """Retrieves a list of all index rebuild operation identifiers. When invoking this operation in a Neptune
        cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached
        that allows the neptune-db:ListIndexRebuilds IAM action in that cluster.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientTimeoutException ConstraintViolationException;
                IllegalArgumentException; InvalidArgumentException; InvalidParameterException;
                PreconditionsFailedException; UnsupportedOperationException InternalFailureException
                MethodNotAllowedException TooManyRequestsException ``error`` is ``ConstraintViolationException |
                NeptuneDbAccessDeniedException | MethodNotAllowedException | ClientTimeoutException |
                TooManyRequestsException | InternalFailureException | RawError``."""
        return unwrap(self._with_raw_response.list_index_rebuilds(request_options=request_options))

    def start_index_rebuild(
        self,
        *,
        scope: ScopeStartIndexRebuildOrStr | None = None,
        concurrency: int | None = None,
        write_buffer_size: WriteBufferSizeStartIndexRebuildOrStr | None = None,
        body: StorageIndexesRebuildsRequest | StorageIndexesRebuildsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartIndexRebuildOutput:
        """Initiates an index rebuild operation to optimize storage and improve query performance. The rebuild operation
        reorganizes index to reclaim space and improve efficiency. When invoking this operation in a Neptune cluster
        that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that
        allows the neptune-db:StartIndexRebuild IAM action in that cluster.

        Args:
            scope: Specifies the scope of the rebuild operation. Possible values are: ALL - Rebuild all (quads and
                dictionaries). This is the default if not specified. QUADS - Rebuild only the quad indexes. DICTIONARIES
                - Rebuild only the dictionaries.
            concurrency: The number of concurrent indexes to rebuild in parallel. If not specified, defaults to 1. Valid
                values are between 1 and the number of vCPUs available on the writer instance. If the value exceeds the
                available vCPUs, it is capped at the maximum instead of returning an InvalidParameterException. The
                effective (capped) value is returned in the response. Higher concurrency can shorten the overall
                rebuild, but also increases CPU and I/O load during the operation.
            write_buffer_size: Controls the buffer size used for tracking concurrent write operations during the index
                rebuild. If your database has high write traffic during the rebuild, a larger buffer prevents the
                operation from failing due to buffer overflow. Possible values are: LOW - Suitable for databases with
                light to moderate write activity. This is the default. MEDIUM - Recommended for databases with sustained
                write traffic or bulk loading. HIGH - Use when rebuilding indexes during heavy write workloads or
                continuous bulk data ingestion. If your rebuild fails and you are actively writing data to the database,
                retr
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientTimeoutException ConcurrentModificationException;
                InternalFailureException; MemoryLimitExceededException; ServerShutdownException
                ConstraintViolationException; IllegalArgumentException; InvalidArgumentException;
                InvalidParameterException; PreconditionsFailedException; ReadOnlyViolationException;
                UnsupportedOperationException MethodNotAllowedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``ConstraintViolationException | NeptuneDbAccessDeniedException |
                NeptuneDbResourceNotFoundException | MethodNotAllowedException | ClientTimeoutException |
                TooManyRequestsException | ConcurrentModificationException | RawError``."""
        return unwrap(
            self._with_raw_response.start_index_rebuild(
                scope=scope,
                concurrency=concurrency,
                write_buffer_size=write_buffer_size,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> StorageWithRawResponse:
        return self._with_raw_response


class AsyncStorage:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStorageWithRawResponse(client, server, auth)

    async def get_index_rebuild_status(
        self, rebuild_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetIndexRebuildStatusOutput:
        """Retrieves the status of an index rebuild operation. When invoking this operation in a Neptune cluster that
        has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows
        the neptune-db:GetIndexRebuildStatus IAM action in that cluster.

        Args:
            rebuild_id: The unique identifier of the index rebuild job returned by the StartIndexRebuild operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientTimeoutException ConstraintViolationException;
                IllegalArgumentException; InvalidArgumentException; InvalidParameterException;
                PreconditionsFailedException; UnsupportedOperationException; ValidationException
                InternalFailureException MethodNotAllowedException TooManyRequestsException ``error`` is
                ``ConstraintViolationException | NeptuneDbAccessDeniedException | MethodNotAllowedException |
                ClientTimeoutException | TooManyRequestsException | InternalFailureException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_index_rebuild_status(rebuild_id, request_options=request_options)
        )

    async def get_storage_info(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> GetStorageOutput:
        """Retrieves storage information for the Neptune database instance, including approximate total storage used and
        per-category size and entry counts. Storage categories include: Quad indexes - the indexes that store graph
        data, for both RDF (SPARQL) and Property Graph (Gremlin/openCypher) models. Dictionaries - the term
        dictionaries, including total dictionary storage and the portion used by blob (large value) entries. Undo logs -
        the undo logs, reported as a total size and the number of entries in the undo log list. Streams - the change-log
        streams. Schema - the schema. DFE statistics - the DFE engine statistics. System metadata - internal system
        metadata. When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or
        role making the request must have a policy attached that allows the neptune-db:GetStorageInfo IAM action in that
        cluster.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientTimeoutException ConstraintViolationException;
                IllegalArgumentException; InvalidArgumentException; InvalidParameterException;
                PreconditionsFailedException; UnsupportedOperationException InternalFailureException;
                ServerShutdownException MethodNotAllowedException TooManyRequestsException ``error`` is
                ``ConstraintViolationException | NeptuneDbAccessDeniedException | MethodNotAllowedException |
                ClientTimeoutException | TooManyRequestsException | InternalFailureException | RawError``."""
        return unwrap(await self._with_raw_response.get_storage_info(request_options=request_options))

    async def list_index_rebuilds(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ListIndexRebuildsOutput:
        """Retrieves a list of all index rebuild operation identifiers. When invoking this operation in a Neptune
        cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached
        that allows the neptune-db:ListIndexRebuilds IAM action in that cluster.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientTimeoutException ConstraintViolationException;
                IllegalArgumentException; InvalidArgumentException; InvalidParameterException;
                PreconditionsFailedException; UnsupportedOperationException InternalFailureException
                MethodNotAllowedException TooManyRequestsException ``error`` is ``ConstraintViolationException |
                NeptuneDbAccessDeniedException | MethodNotAllowedException | ClientTimeoutException |
                TooManyRequestsException | InternalFailureException | RawError``."""
        return unwrap(await self._with_raw_response.list_index_rebuilds(request_options=request_options))

    async def start_index_rebuild(
        self,
        *,
        scope: ScopeStartIndexRebuildOrStr | None = None,
        concurrency: int | None = None,
        write_buffer_size: WriteBufferSizeStartIndexRebuildOrStr | None = None,
        body: StorageIndexesRebuildsRequest | StorageIndexesRebuildsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartIndexRebuildOutput:
        """Initiates an index rebuild operation to optimize storage and improve query performance. The rebuild operation
        reorganizes index to reclaim space and improve efficiency. When invoking this operation in a Neptune cluster
        that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that
        allows the neptune-db:StartIndexRebuild IAM action in that cluster.

        Args:
            scope: Specifies the scope of the rebuild operation. Possible values are: ALL - Rebuild all (quads and
                dictionaries). This is the default if not specified. QUADS - Rebuild only the quad indexes. DICTIONARIES
                - Rebuild only the dictionaries.
            concurrency: The number of concurrent indexes to rebuild in parallel. If not specified, defaults to 1. Valid
                values are between 1 and the number of vCPUs available on the writer instance. If the value exceeds the
                available vCPUs, it is capped at the maximum instead of returning an InvalidParameterException. The
                effective (capped) value is returned in the response. Higher concurrency can shorten the overall
                rebuild, but also increases CPU and I/O load during the operation.
            write_buffer_size: Controls the buffer size used for tracking concurrent write operations during the index
                rebuild. If your database has high write traffic during the rebuild, a larger buffer prevents the
                operation from failing due to buffer overflow. Possible values are: LOW - Suitable for databases with
                light to moderate write activity. This is the default. MEDIUM - Recommended for databases with sustained
                write traffic or bulk loading. HIGH - Use when rebuilding indexes during heavy write workloads or
                continuous bulk data ingestion. If your rebuild fails and you are actively writing data to the database,
                retr
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientTimeoutException ConcurrentModificationException;
                InternalFailureException; MemoryLimitExceededException; ServerShutdownException
                ConstraintViolationException; IllegalArgumentException; InvalidArgumentException;
                InvalidParameterException; PreconditionsFailedException; ReadOnlyViolationException;
                UnsupportedOperationException MethodNotAllowedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``ConstraintViolationException | NeptuneDbAccessDeniedException |
                NeptuneDbResourceNotFoundException | MethodNotAllowedException | ClientTimeoutException |
                TooManyRequestsException | ConcurrentModificationException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_index_rebuild(
                scope=scope,
                concurrency=concurrency,
                write_buffer_size=write_buffer_size,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncStorageWithRawResponse:
        return self._with_raw_response


class StorageWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_index_rebuild_status(
        self, rebuild_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetIndexRebuildStatusOutput, GetIndexRebuildStatusErrorBody]:
        """Retrieves the status of an index rebuild operation. When invoking this operation in a Neptune cluster that
        has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows
        the neptune-db:GetIndexRebuildStatus IAM action in that cluster.

        Args:
            rebuild_id: The unique identifier of the index rebuild job returned by the StartIndexRebuild operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_neptune_open_cypher_api("/storage/indexes/rebuilds/{rebuildId}"),
            path_params=[param[str]("rebuildId", rebuild_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetIndexRebuildStatusOutput],
            error_mapper=get_index_rebuild_status_error_mapper,
            request_options=request_options,
        )

    def get_storage_info(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetStorageOutput, GetStorageInfoErrorBody]:
        """Retrieves storage information for the Neptune database instance, including approximate total storage used and
        per-category size and entry counts. Storage categories include: Quad indexes - the indexes that store graph
        data, for both RDF (SPARQL) and Property Graph (Gremlin/openCypher) models. Dictionaries - the term
        dictionaries, including total dictionary storage and the portion used by blob (large value) entries. Undo logs -
        the undo logs, reported as a total size and the number of entries in the undo log list. Streams - the change-log
        streams. Schema - the schema. DFE statistics - the DFE engine statistics. System metadata - internal system
        metadata. When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or
        role making the request must have a policy attached that allows the neptune-db:GetStorageInfo IAM action in that
        cluster.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_neptune_open_cypher_api("/storage/info"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetStorageOutput],
            error_mapper=get_storage_info_error_mapper,
            request_options=request_options,
        )

    def list_index_rebuilds(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ListIndexRebuildsOutput, ListIndexRebuildsErrorBody]:
        """Retrieves a list of all index rebuild operation identifiers. When invoking this operation in a Neptune
        cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached
        that allows the neptune-db:ListIndexRebuilds IAM action in that cluster.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_neptune_open_cypher_api("/storage/indexes/rebuilds"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListIndexRebuildsOutput],
            error_mapper=list_index_rebuilds_error_mapper,
            request_options=request_options,
        )

    def start_index_rebuild(
        self,
        *,
        scope: ScopeStartIndexRebuildOrStr | None = None,
        concurrency: int | None = None,
        write_buffer_size: WriteBufferSizeStartIndexRebuildOrStr | None = None,
        body: StorageIndexesRebuildsRequest | StorageIndexesRebuildsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartIndexRebuildOutput, StartIndexRebuildErrorBody]:
        """Initiates an index rebuild operation to optimize storage and improve query performance. The rebuild operation
        reorganizes index to reclaim space and improve efficiency. When invoking this operation in a Neptune cluster
        that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that
        allows the neptune-db:StartIndexRebuild IAM action in that cluster.

        Args:
            scope: Specifies the scope of the rebuild operation. Possible values are: ALL - Rebuild all (quads and
                dictionaries). This is the default if not specified. QUADS - Rebuild only the quad indexes. DICTIONARIES
                - Rebuild only the dictionaries.
            concurrency: The number of concurrent indexes to rebuild in parallel. If not specified, defaults to 1. Valid
                values are between 1 and the number of vCPUs available on the writer instance. If the value exceeds the
                available vCPUs, it is capped at the maximum instead of returning an InvalidParameterException. The
                effective (capped) value is returned in the response. Higher concurrency can shorten the overall
                rebuild, but also increases CPU and I/O load during the operation.
            write_buffer_size: Controls the buffer size used for tracking concurrent write operations during the index
                rebuild. If your database has high write traffic during the rebuild, a larger buffer prevents the
                operation from failing due to buffer overflow. Possible values are: LOW - Suitable for databases with
                light to moderate write activity. This is the default. MEDIUM - Recommended for databases with sustained
                write traffic or bulk loading. HIGH - Use when rebuilding indexes during heavy write workloads or
                continuous bulk data ingestion. If your rebuild fails and you are actively writing data to the database,
                retr
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_neptune_open_cypher_api("/storage/indexes/rebuilds"),
            query_params=[
                param[ScopeStartIndexRebuildOrStr | None]("scope", scope),
                param[int | None]("concurrency", concurrency),
                param[WriteBufferSizeStartIndexRebuildOrStr | None]("writeBufferSize", write_buffer_size),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StorageIndexesRebuildsRequest | StorageIndexesRebuildsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartIndexRebuildOutput],
            error_mapper=start_index_rebuild_error_mapper,
            request_options=request_options,
        )


class AsyncStorageWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_index_rebuild_status(
        self, rebuild_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetIndexRebuildStatusOutput, GetIndexRebuildStatusErrorBody]:
        """Retrieves the status of an index rebuild operation. When invoking this operation in a Neptune cluster that
        has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows
        the neptune-db:GetIndexRebuildStatus IAM action in that cluster.

        Args:
            rebuild_id: The unique identifier of the index rebuild job returned by the StartIndexRebuild operation.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_neptune_open_cypher_api("/storage/indexes/rebuilds/{rebuildId}"),
            path_params=[param[str]("rebuildId", rebuild_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetIndexRebuildStatusOutput],
            error_mapper=get_index_rebuild_status_error_mapper,
            request_options=request_options,
        )

    async def get_storage_info(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetStorageOutput, GetStorageInfoErrorBody]:
        """Retrieves storage information for the Neptune database instance, including approximate total storage used and
        per-category size and entry counts. Storage categories include: Quad indexes - the indexes that store graph
        data, for both RDF (SPARQL) and Property Graph (Gremlin/openCypher) models. Dictionaries - the term
        dictionaries, including total dictionary storage and the portion used by blob (large value) entries. Undo logs -
        the undo logs, reported as a total size and the number of entries in the undo log list. Streams - the change-log
        streams. Schema - the schema. DFE statistics - the DFE engine statistics. System metadata - internal system
        metadata. When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or
        role making the request must have a policy attached that allows the neptune-db:GetStorageInfo IAM action in that
        cluster.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_neptune_open_cypher_api("/storage/info"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetStorageOutput],
            error_mapper=get_storage_info_error_mapper,
            request_options=request_options,
        )

    async def list_index_rebuilds(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ListIndexRebuildsOutput, ListIndexRebuildsErrorBody]:
        """Retrieves a list of all index rebuild operation identifiers. When invoking this operation in a Neptune
        cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached
        that allows the neptune-db:ListIndexRebuilds IAM action in that cluster.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_neptune_open_cypher_api("/storage/indexes/rebuilds"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListIndexRebuildsOutput],
            error_mapper=list_index_rebuilds_error_mapper,
            request_options=request_options,
        )

    async def start_index_rebuild(
        self,
        *,
        scope: ScopeStartIndexRebuildOrStr | None = None,
        concurrency: int | None = None,
        write_buffer_size: WriteBufferSizeStartIndexRebuildOrStr | None = None,
        body: StorageIndexesRebuildsRequest | StorageIndexesRebuildsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartIndexRebuildOutput, StartIndexRebuildErrorBody]:
        """Initiates an index rebuild operation to optimize storage and improve query performance. The rebuild operation
        reorganizes index to reclaim space and improve efficiency. When invoking this operation in a Neptune cluster
        that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that
        allows the neptune-db:StartIndexRebuild IAM action in that cluster.

        Args:
            scope: Specifies the scope of the rebuild operation. Possible values are: ALL - Rebuild all (quads and
                dictionaries). This is the default if not specified. QUADS - Rebuild only the quad indexes. DICTIONARIES
                - Rebuild only the dictionaries.
            concurrency: The number of concurrent indexes to rebuild in parallel. If not specified, defaults to 1. Valid
                values are between 1 and the number of vCPUs available on the writer instance. If the value exceeds the
                available vCPUs, it is capped at the maximum instead of returning an InvalidParameterException. The
                effective (capped) value is returned in the response. Higher concurrency can shorten the overall
                rebuild, but also increases CPU and I/O load during the operation.
            write_buffer_size: Controls the buffer size used for tracking concurrent write operations during the index
                rebuild. If your database has high write traffic during the rebuild, a larger buffer prevents the
                operation from failing due to buffer overflow. Possible values are: LOW - Suitable for databases with
                light to moderate write activity. This is the default. MEDIUM - Recommended for databases with sustained
                write traffic or bulk loading. HIGH - Use when rebuilding indexes during heavy write workloads or
                continuous bulk data ingestion. If your rebuild fails and you are actively writing data to the database,
                retr
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_neptune_open_cypher_api("/storage/indexes/rebuilds"),
            query_params=[
                param[ScopeStartIndexRebuildOrStr | None]("scope", scope),
                param[int | None]("concurrency", concurrency),
                param[WriteBufferSizeStartIndexRebuildOrStr | None]("writeBufferSize", write_buffer_size),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StorageIndexesRebuildsRequest | StorageIndexesRebuildsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartIndexRebuildOutput],
            error_mapper=start_index_rebuild_error_mapper,
            request_options=request_options,
        )
