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
    async_json_decoder,
    empty_response,
    form_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.add_tags_to_resource_error import AddTagsToResourceErrorBody, add_tags_to_resource_error_mapper
from ..errors.list_tags_for_resource2_error import ListTagsForResource2ErrorBody, list_tags_for_resource2_error_mapper
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..models.action_add_tags_to_resource_request import (
    ActionAddTagsToResourceRequest,
    ActionAddTagsToResourceRequestDict,
)
from ..models.action_list_tags_for_resource_request import (
    ActionListTagsForResourceRequest,
    ActionListTagsForResourceRequestDict,
)
from ..models.list_tags_for_resource_output import ListTagsForResourceOutput
from ..server.server import Server


class AmazonNeptuneManagementApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AmazonNeptuneManagementApiWithRawResponse(client, server, auth)

    def add_tags_to_resource(
        self,
        body: ActionAddTagsToResourceRequest | ActionAddTagsToResourceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds metadata tags to an Amazon Neptune resource. These tags can also be used with cost allocation reporting
        to track cost associated with Amazon Neptune resources, or used in a Condition statement in an IAM policy for
        Amazon Neptune.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault; DBInstanceNotFoundFault; DBSnapshotNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.add_tags_to_resource(body, request_options=request_options))

    def list_tags_for_resource(
        self,
        body: ActionListTagsForResourceRequest | ActionListTagsForResourceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all tags on an Amazon Neptune resource.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault; DBInstanceNotFoundFault; DBSnapshotNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(body, request_options=request_options))

    def list_tags_for_resource2(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ListTagsForResourceOutput:
        """Lists tags associated with a specified resource.

        Args:
            resource_arn: The ARN of the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource2(resource_arn, request_options=request_options))

    @property
    def with_raw_response(self) -> AmazonNeptuneManagementApiWithRawResponse:
        return self._with_raw_response


class AsyncAmazonNeptuneManagementApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAmazonNeptuneManagementApiWithRawResponse(client, server, auth)

    async def add_tags_to_resource(
        self,
        body: ActionAddTagsToResourceRequest | ActionAddTagsToResourceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds metadata tags to an Amazon Neptune resource. These tags can also be used with cost allocation reporting
        to track cost associated with Amazon Neptune resources, or used in a Condition statement in an IAM policy for
        Amazon Neptune.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault; DBInstanceNotFoundFault; DBSnapshotNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.add_tags_to_resource(body, request_options=request_options))

    async def list_tags_for_resource(
        self,
        body: ActionListTagsForResourceRequest | ActionListTagsForResourceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all tags on an Amazon Neptune resource.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault; DBInstanceNotFoundFault; DBSnapshotNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_tags_for_resource(body, request_options=request_options))

    async def list_tags_for_resource2(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ListTagsForResourceOutput:
        """Lists tags associated with a specified resource.

        Args:
            resource_arn: The ARN of the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource2(resource_arn, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncAmazonNeptuneManagementApiWithRawResponse:
        return self._with_raw_response


class AmazonNeptuneManagementApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_tags_to_resource(
        self,
        body: ActionAddTagsToResourceRequest | ActionAddTagsToResourceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddTagsToResourceErrorBody]:
        """Adds metadata tags to an Amazon Neptune resource. These tags can also be used with cost allocation reporting
        to track cost associated with Amazon Neptune resources, or used in a Condition statement in an IAM policy for
        Amazon Neptune.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AddTagsToResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAddTagsToResourceRequest | ActionAddTagsToResourceRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=add_tags_to_resource_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self,
        body: ActionListTagsForResourceRequest | ActionListTagsForResourceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Lists all tags on an Amazon Neptune resource.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListTagsForResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListTagsForResourceRequest | ActionListTagsForResourceRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource2(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ListTagsForResourceOutput, ListTagsForResource2ErrorBody]:
        """Lists tags associated with a specified resource.

        Args:
            resource_arn: The ARN of the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4_neptune_graph,
            decoder=json_decoder[ListTagsForResourceOutput],
            error_mapper=list_tags_for_resource2_error_mapper,
            request_options=request_options,
        )


class AsyncAmazonNeptuneManagementApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_tags_to_resource(
        self,
        body: ActionAddTagsToResourceRequest | ActionAddTagsToResourceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddTagsToResourceErrorBody]:
        """Adds metadata tags to an Amazon Neptune resource. These tags can also be used with cost allocation reporting
        to track cost associated with Amazon Neptune resources, or used in a Condition statement in an IAM policy for
        Amazon Neptune.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AddTagsToResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAddTagsToResourceRequest | ActionAddTagsToResourceRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=add_tags_to_resource_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self,
        body: ActionListTagsForResourceRequest | ActionListTagsForResourceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Lists all tags on an Amazon Neptune resource.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListTagsForResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListTagsForResourceRequest | ActionListTagsForResourceRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource2(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ListTagsForResourceOutput, ListTagsForResource2ErrorBody]:
        """Lists tags associated with a specified resource.

        Args:
            resource_arn: The ARN of the resource.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4_neptune_graph,
            decoder=async_json_decoder[ListTagsForResourceOutput],
            error_mapper=list_tags_for_resource2_error_mapper,
            request_options=request_options,
        )
