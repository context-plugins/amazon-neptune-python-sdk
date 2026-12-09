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
from ..errors.create_event_subscription_error import (
    CreateEventSubscriptionErrorBody,
    create_event_subscription_error_mapper,
)
from ..errors.delete_event_subscription_error import (
    DeleteEventSubscriptionErrorBody,
    delete_event_subscription_error_mapper,
)
from ..errors.describe_event_subscriptions_error import (
    DescribeEventSubscriptionsErrorBody,
    describe_event_subscriptions_error_mapper,
)
from ..errors.modify_event_subscription_error import (
    ModifyEventSubscriptionErrorBody,
    modify_event_subscription_error_mapper,
)
from ..models.action_create_event_subscription_request import (
    ActionCreateEventSubscriptionRequest,
    ActionCreateEventSubscriptionRequestDict,
)
from ..models.action_delete_event_subscription_request import (
    ActionDeleteEventSubscriptionRequest,
    ActionDeleteEventSubscriptionRequestDict,
)
from ..models.action_describe_event_subscriptions_request import (
    ActionDescribeEventSubscriptionsRequest,
    ActionDescribeEventSubscriptionsRequestDict,
)
from ..models.action_modify_event_subscription_request import (
    ActionModifyEventSubscriptionRequest,
    ActionModifyEventSubscriptionRequestDict,
)
from ..server.server import Server


class EventSubscriptionApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EventSubscriptionApiWithRawResponse(client, server, auth)

    def create_event_subscription(
        self,
        body: ActionCreateEventSubscriptionRequest | ActionCreateEventSubscriptionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an event notification subscription. This action requires a topic ARN (Amazon Resource Name) created
        by either the Neptune console, the SNS console, or the SNS API. To obtain an ARN with SNS, you must create a
        topic in Amazon SNS and subscribe to the topic. The ARN is displayed in the SNS console. You can specify the
        type of source (SourceType) you want to be notified of, provide a list of Neptune sources (SourceIds) that
        triggers the events, and provide a list of event categories (EventCategories) for events you want to be notified
        of. For example, you can specify SourceType = db-instance, SourceIds = mydbinstance1, mydbinstance2 and
        EventCategories = Availability, Backup. If you specify both the SourceType and SourceIds, such as SourceType =
        db-instance and SourceIdentifier = myDBInstance1, you are notified of all the db-instance events for the
        specified source. If you specify a SourceType but do not specify a SourceIdentifier, you receive notice of the
        events for that source type for all your Neptune sources. If you do not specify either the SourceType nor the
        SourceIdentifier, you are notified of events generated from all Neptune sources belonging to your customer
        accoun

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EventSubscriptionQuotaExceededFault; SNSInvalidTopicFault; SNSNoAuthorizationFault;
                SubscriptionAlreadyExistFault SNSTopicArnNotFoundFault; SourceNotFoundFault;
                SubscriptionCategoryNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_event_subscription(body, request_options=request_options))

    def delete_event_subscription(
        self,
        body: ActionDeleteEventSubscriptionRequest | ActionDeleteEventSubscriptionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an event notification subscription.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidEventSubscriptionStateFault SubscriptionNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_event_subscription(body, request_options=request_options))

    def describe_event_subscriptions(
        self,
        body: ActionDescribeEventSubscriptionsRequest | ActionDescribeEventSubscriptionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all the subscription descriptions for a customer account. The description for a subscription includes
        SubscriptionName, SNSTopicARN, CustomerID, SourceType, SourceID, CreationTime, and Status. If you specify a
        SubscriptionName, lists the description for that subscription.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: SubscriptionNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_event_subscriptions(body, request_options=request_options))

    def modify_event_subscription(
        self,
        body: ActionModifyEventSubscriptionRequest | ActionModifyEventSubscriptionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies an existing event notification subscription. Note that you can't modify the source identifiers using
        this call; to change source identifiers for a subscription, use the AddSourceIdentifierToSubscription and
        RemoveSourceIdentifierFromSubscription calls. You can see a list of the event categories for a given SourceType
        by using the DescribeEventCategories action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EventSubscriptionQuotaExceededFault; SNSInvalidTopicFault; SNSNoAuthorizationFault
                SNSTopicArnNotFoundFault; SubscriptionCategoryNotFoundFault; SubscriptionNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.modify_event_subscription(body, request_options=request_options))

    @property
    def with_raw_response(self) -> EventSubscriptionApiWithRawResponse:
        return self._with_raw_response


class AsyncEventSubscriptionApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEventSubscriptionApiWithRawResponse(client, server, auth)

    async def create_event_subscription(
        self,
        body: ActionCreateEventSubscriptionRequest | ActionCreateEventSubscriptionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an event notification subscription. This action requires a topic ARN (Amazon Resource Name) created
        by either the Neptune console, the SNS console, or the SNS API. To obtain an ARN with SNS, you must create a
        topic in Amazon SNS and subscribe to the topic. The ARN is displayed in the SNS console. You can specify the
        type of source (SourceType) you want to be notified of, provide a list of Neptune sources (SourceIds) that
        triggers the events, and provide a list of event categories (EventCategories) for events you want to be notified
        of. For example, you can specify SourceType = db-instance, SourceIds = mydbinstance1, mydbinstance2 and
        EventCategories = Availability, Backup. If you specify both the SourceType and SourceIds, such as SourceType =
        db-instance and SourceIdentifier = myDBInstance1, you are notified of all the db-instance events for the
        specified source. If you specify a SourceType but do not specify a SourceIdentifier, you receive notice of the
        events for that source type for all your Neptune sources. If you do not specify either the SourceType nor the
        SourceIdentifier, you are notified of events generated from all Neptune sources belonging to your customer
        accoun

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EventSubscriptionQuotaExceededFault; SNSInvalidTopicFault; SNSNoAuthorizationFault;
                SubscriptionAlreadyExistFault SNSTopicArnNotFoundFault; SourceNotFoundFault;
                SubscriptionCategoryNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_event_subscription(body, request_options=request_options))

    async def delete_event_subscription(
        self,
        body: ActionDeleteEventSubscriptionRequest | ActionDeleteEventSubscriptionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an event notification subscription.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidEventSubscriptionStateFault SubscriptionNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_event_subscription(body, request_options=request_options))

    async def describe_event_subscriptions(
        self,
        body: ActionDescribeEventSubscriptionsRequest | ActionDescribeEventSubscriptionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all the subscription descriptions for a customer account. The description for a subscription includes
        SubscriptionName, SNSTopicARN, CustomerID, SourceType, SourceID, CreationTime, and Status. If you specify a
        SubscriptionName, lists the description for that subscription.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: SubscriptionNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_event_subscriptions(body, request_options=request_options))

    async def modify_event_subscription(
        self,
        body: ActionModifyEventSubscriptionRequest | ActionModifyEventSubscriptionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies an existing event notification subscription. Note that you can't modify the source identifiers using
        this call; to change source identifiers for a subscription, use the AddSourceIdentifierToSubscription and
        RemoveSourceIdentifierFromSubscription calls. You can see a list of the event categories for a given SourceType
        by using the DescribeEventCategories action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EventSubscriptionQuotaExceededFault; SNSInvalidTopicFault; SNSNoAuthorizationFault
                SNSTopicArnNotFoundFault; SubscriptionCategoryNotFoundFault; SubscriptionNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.modify_event_subscription(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncEventSubscriptionApiWithRawResponse:
        return self._with_raw_response


class EventSubscriptionApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_event_subscription(
        self,
        body: ActionCreateEventSubscriptionRequest | ActionCreateEventSubscriptionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateEventSubscriptionErrorBody]:
        """Creates an event notification subscription. This action requires a topic ARN (Amazon Resource Name) created
        by either the Neptune console, the SNS console, or the SNS API. To obtain an ARN with SNS, you must create a
        topic in Amazon SNS and subscribe to the topic. The ARN is displayed in the SNS console. You can specify the
        type of source (SourceType) you want to be notified of, provide a list of Neptune sources (SourceIds) that
        triggers the events, and provide a list of event categories (EventCategories) for events you want to be notified
        of. For example, you can specify SourceType = db-instance, SourceIds = mydbinstance1, mydbinstance2 and
        EventCategories = Availability, Backup. If you specify both the SourceType and SourceIds, such as SourceType =
        db-instance and SourceIdentifier = myDBInstance1, you are notified of all the db-instance events for the
        specified source. If you specify a SourceType but do not specify a SourceIdentifier, you receive notice of the
        events for that source type for all your Neptune sources. If you do not specify either the SourceType nor the
        SourceIdentifier, you are notified of events generated from all Neptune sources belonging to your customer
        accoun

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateEventSubscription"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateEventSubscriptionRequest | ActionCreateEventSubscriptionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_event_subscription_error_mapper,
            request_options=request_options,
        )

    def delete_event_subscription(
        self,
        body: ActionDeleteEventSubscriptionRequest | ActionDeleteEventSubscriptionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteEventSubscriptionErrorBody]:
        """Deletes an event notification subscription.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteEventSubscription"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteEventSubscriptionRequest | ActionDeleteEventSubscriptionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_event_subscription_error_mapper,
            request_options=request_options,
        )

    def describe_event_subscriptions(
        self,
        body: ActionDescribeEventSubscriptionsRequest | ActionDescribeEventSubscriptionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeEventSubscriptionsErrorBody]:
        """Lists all the subscription descriptions for a customer account. The description for a subscription includes
        SubscriptionName, SNSTopicARN, CustomerID, SourceType, SourceID, CreationTime, and Status. If you specify a
        SubscriptionName, lists the description for that subscription.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeEventSubscriptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeEventSubscriptionsRequest | ActionDescribeEventSubscriptionsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_event_subscriptions_error_mapper,
            request_options=request_options,
        )

    def modify_event_subscription(
        self,
        body: ActionModifyEventSubscriptionRequest | ActionModifyEventSubscriptionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyEventSubscriptionErrorBody]:
        """Modifies an existing event notification subscription. Note that you can't modify the source identifiers using
        this call; to change source identifiers for a subscription, use the AddSourceIdentifierToSubscription and
        RemoveSourceIdentifierFromSubscription calls. You can see a list of the event categories for a given SourceType
        by using the DescribeEventCategories action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyEventSubscription"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyEventSubscriptionRequest | ActionModifyEventSubscriptionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_event_subscription_error_mapper,
            request_options=request_options,
        )


class AsyncEventSubscriptionApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_event_subscription(
        self,
        body: ActionCreateEventSubscriptionRequest | ActionCreateEventSubscriptionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateEventSubscriptionErrorBody]:
        """Creates an event notification subscription. This action requires a topic ARN (Amazon Resource Name) created
        by either the Neptune console, the SNS console, or the SNS API. To obtain an ARN with SNS, you must create a
        topic in Amazon SNS and subscribe to the topic. The ARN is displayed in the SNS console. You can specify the
        type of source (SourceType) you want to be notified of, provide a list of Neptune sources (SourceIds) that
        triggers the events, and provide a list of event categories (EventCategories) for events you want to be notified
        of. For example, you can specify SourceType = db-instance, SourceIds = mydbinstance1, mydbinstance2 and
        EventCategories = Availability, Backup. If you specify both the SourceType and SourceIds, such as SourceType =
        db-instance and SourceIdentifier = myDBInstance1, you are notified of all the db-instance events for the
        specified source. If you specify a SourceType but do not specify a SourceIdentifier, you receive notice of the
        events for that source type for all your Neptune sources. If you do not specify either the SourceType nor the
        SourceIdentifier, you are notified of events generated from all Neptune sources belonging to your customer
        accoun

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateEventSubscription"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateEventSubscriptionRequest | ActionCreateEventSubscriptionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_event_subscription_error_mapper,
            request_options=request_options,
        )

    async def delete_event_subscription(
        self,
        body: ActionDeleteEventSubscriptionRequest | ActionDeleteEventSubscriptionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteEventSubscriptionErrorBody]:
        """Deletes an event notification subscription.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteEventSubscription"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteEventSubscriptionRequest | ActionDeleteEventSubscriptionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_event_subscription_error_mapper,
            request_options=request_options,
        )

    async def describe_event_subscriptions(
        self,
        body: ActionDescribeEventSubscriptionsRequest | ActionDescribeEventSubscriptionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeEventSubscriptionsErrorBody]:
        """Lists all the subscription descriptions for a customer account. The description for a subscription includes
        SubscriptionName, SNSTopicARN, CustomerID, SourceType, SourceID, CreationTime, and Status. If you specify a
        SubscriptionName, lists the description for that subscription.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeEventSubscriptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeEventSubscriptionsRequest | ActionDescribeEventSubscriptionsRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_event_subscriptions_error_mapper,
            request_options=request_options,
        )

    async def modify_event_subscription(
        self,
        body: ActionModifyEventSubscriptionRequest | ActionModifyEventSubscriptionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyEventSubscriptionErrorBody]:
        """Modifies an existing event notification subscription. Note that you can't modify the source identifiers using
        this call; to change source identifiers for a subscription, use the AddSourceIdentifierToSubscription and
        RemoveSourceIdentifierFromSubscription calls. You can see a list of the event categories for a given SourceType
        by using the DescribeEventCategories action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyEventSubscription"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyEventSubscriptionRequest | ActionModifyEventSubscriptionRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_event_subscription_error_mapper,
            request_options=request_options,
        )
