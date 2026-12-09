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
from ..errors.create_db_parameter_group_error import (
    CreateDbParameterGroupErrorBody,
    create_db_parameter_group_error_mapper,
)
from ..errors.delete_db_parameter_group_error import (
    DeleteDbParameterGroupErrorBody,
    delete_db_parameter_group_error_mapper,
)
from ..errors.describe_db_parameter_groups_error import (
    DescribeDbParameterGroupsErrorBody,
    describe_db_parameter_groups_error_mapper,
)
from ..errors.modify_db_parameter_group_error import (
    ModifyDbParameterGroupErrorBody,
    modify_db_parameter_group_error_mapper,
)
from ..errors.reset_db_parameter_group_error import (
    ResetDbParameterGroupErrorBody,
    reset_db_parameter_group_error_mapper,
)
from ..models.action_create_db_parameter_group_request import (
    ActionCreateDbParameterGroupRequest,
    ActionCreateDbParameterGroupRequestDict,
)
from ..models.action_delete_db_parameter_group_request import (
    ActionDeleteDbParameterGroupRequest,
    ActionDeleteDbParameterGroupRequestDict,
)
from ..models.action_describe_db_parameter_groups_request import (
    ActionDescribeDbParameterGroupsRequest,
    ActionDescribeDbParameterGroupsRequestDict,
)
from ..models.action_modify_db_parameter_group_request import (
    ActionModifyDbParameterGroupRequest,
    ActionModifyDbParameterGroupRequestDict,
)
from ..models.action_reset_db_parameter_group_request import (
    ActionResetDbParameterGroupRequest,
    ActionResetDbParameterGroupRequestDict,
)
from ..server.server import Server


class DbParameterGroupApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DbParameterGroupApiWithRawResponse(client, server, auth)

    def create_db_parameter_group(
        self,
        body: ActionCreateDbParameterGroupRequest | ActionCreateDbParameterGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new DB parameter group. A DB parameter group is initially created with the default parameters for
        the database engine used by the DB instance. To provide custom values for any of the parameters, you must modify
        the group after creating it using ModifyDBParameterGroup. Once you've created a DB parameter group, you need to
        associate it with your DB instance using ModifyDBInstance. When you associate a new DB parameter group with a
        running DB instance, you need to reboot the DB instance without failover for the new DB parameter group and
        associated settings to take effect. After you create a DB parameter group, you should wait at least 5 minutes
        before creating your first DB instance that uses that DB parameter group as the default parameter group. This
        allows Amazon Neptune to fully complete the create action before the parameter group is used as the default for
        a new DB instance. This is especially important for parameters that are critical when creating the default
        database for a DB instance, such as the character set for the default database defined by the
        character_set_database parameter. You can use the Parameter Groups option of the Amazon Neptune console or the
        Descr

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupAlreadyExistsFault; DBParameterGroupQuotaExceededFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_db_parameter_group(body, request_options=request_options))

    def delete_db_parameter_group(
        self,
        body: ActionDeleteDbParameterGroupRequest | ActionDeleteDbParameterGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a specified DBParameterGroup. The DBParameterGroup to be deleted can't be associated with any DB
        instances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupNotFoundFault InvalidDBParameterGroupStateFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_db_parameter_group(body, request_options=request_options))

    def describe_db_parameter_groups(
        self,
        body: ActionDescribeDbParameterGroupsRequest | ActionDescribeDbParameterGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of DBParameterGroup descriptions. If a DBParameterGroupName is specified, the list will
        contain only the description of the specified DB parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_db_parameter_groups(body, request_options=request_options))

    def modify_db_parameter_group(
        self,
        body: ActionModifyDbParameterGroupRequest | ActionModifyDbParameterGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the parameters of a DB parameter group. To modify more than one parameter, submit a list of the
        following: ParameterName, ParameterValue, and ApplyMethod. A maximum of 20 parameters can be modified in a
        single request. Changes to dynamic parameters are applied immediately. Changes to static parameters require a
        reboot without failover to the DB instance associated with the parameter group before the change can take
        effect. After you modify a DB parameter group, you should wait at least 5 minutes before creating your first DB
        instance that uses that DB parameter group as the default parameter group. This allows Amazon Neptune to fully
        complete the modify action before the parameter group is used as the default for a new DB instance. This is
        especially important for parameters that are critical when creating the default database for a DB instance, such
        as the character set for the default database defined by the character_set_database parameter. You can use the
        Parameter Groups option of the Amazon Neptune console or the DescribeDBParameters command to verify that your DB
        parameter group has been created or modified.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupNotFoundFault InvalidDBParameterGroupStateFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_db_parameter_group(body, request_options=request_options))

    def reset_db_parameter_group(
        self,
        body: ActionResetDbParameterGroupRequest | ActionResetDbParameterGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the parameters of a DB parameter group to the engine/system default value. To reset specific
        parameters, provide a list of the following: ParameterName and ApplyMethod. To reset the entire DB parameter
        group, specify the DBParameterGroup name and ResetAllParameters parameters. When resetting the entire group,
        dynamic parameters are updated immediately and static parameters are set to pending-reboot to take effect on the
        next DB instance restart or RebootDBInstance request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupNotFoundFault InvalidDBParameterGroupStateFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.reset_db_parameter_group(body, request_options=request_options))

    @property
    def with_raw_response(self) -> DbParameterGroupApiWithRawResponse:
        return self._with_raw_response


class AsyncDbParameterGroupApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDbParameterGroupApiWithRawResponse(client, server, auth)

    async def create_db_parameter_group(
        self,
        body: ActionCreateDbParameterGroupRequest | ActionCreateDbParameterGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new DB parameter group. A DB parameter group is initially created with the default parameters for
        the database engine used by the DB instance. To provide custom values for any of the parameters, you must modify
        the group after creating it using ModifyDBParameterGroup. Once you've created a DB parameter group, you need to
        associate it with your DB instance using ModifyDBInstance. When you associate a new DB parameter group with a
        running DB instance, you need to reboot the DB instance without failover for the new DB parameter group and
        associated settings to take effect. After you create a DB parameter group, you should wait at least 5 minutes
        before creating your first DB instance that uses that DB parameter group as the default parameter group. This
        allows Amazon Neptune to fully complete the create action before the parameter group is used as the default for
        a new DB instance. This is especially important for parameters that are critical when creating the default
        database for a DB instance, such as the character set for the default database defined by the
        character_set_database parameter. You can use the Parameter Groups option of the Amazon Neptune console or the
        Descr

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupAlreadyExistsFault; DBParameterGroupQuotaExceededFault ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.create_db_parameter_group(body, request_options=request_options))

    async def delete_db_parameter_group(
        self,
        body: ActionDeleteDbParameterGroupRequest | ActionDeleteDbParameterGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a specified DBParameterGroup. The DBParameterGroup to be deleted can't be associated with any DB
        instances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupNotFoundFault InvalidDBParameterGroupStateFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_db_parameter_group(body, request_options=request_options))

    async def describe_db_parameter_groups(
        self,
        body: ActionDescribeDbParameterGroupsRequest | ActionDescribeDbParameterGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of DBParameterGroup descriptions. If a DBParameterGroupName is specified, the list will
        contain only the description of the specified DB parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_db_parameter_groups(body, request_options=request_options))

    async def modify_db_parameter_group(
        self,
        body: ActionModifyDbParameterGroupRequest | ActionModifyDbParameterGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the parameters of a DB parameter group. To modify more than one parameter, submit a list of the
        following: ParameterName, ParameterValue, and ApplyMethod. A maximum of 20 parameters can be modified in a
        single request. Changes to dynamic parameters are applied immediately. Changes to static parameters require a
        reboot without failover to the DB instance associated with the parameter group before the change can take
        effect. After you modify a DB parameter group, you should wait at least 5 minutes before creating your first DB
        instance that uses that DB parameter group as the default parameter group. This allows Amazon Neptune to fully
        complete the modify action before the parameter group is used as the default for a new DB instance. This is
        especially important for parameters that are critical when creating the default database for a DB instance, such
        as the character set for the default database defined by the character_set_database parameter. You can use the
        Parameter Groups option of the Amazon Neptune console or the DescribeDBParameters command to verify that your DB
        parameter group has been created or modified.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupNotFoundFault InvalidDBParameterGroupStateFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_db_parameter_group(body, request_options=request_options))

    async def reset_db_parameter_group(
        self,
        body: ActionResetDbParameterGroupRequest | ActionResetDbParameterGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the parameters of a DB parameter group to the engine/system default value. To reset specific
        parameters, provide a list of the following: ParameterName and ApplyMethod. To reset the entire DB parameter
        group, specify the DBParameterGroup name and ResetAllParameters parameters. When resetting the entire group,
        dynamic parameters are updated immediately and static parameters are set to pending-reboot to take effect on the
        next DB instance restart or RebootDBInstance request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupNotFoundFault InvalidDBParameterGroupStateFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.reset_db_parameter_group(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDbParameterGroupApiWithRawResponse:
        return self._with_raw_response


class DbParameterGroupApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_db_parameter_group(
        self,
        body: ActionCreateDbParameterGroupRequest | ActionCreateDbParameterGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDbParameterGroupErrorBody]:
        """Creates a new DB parameter group. A DB parameter group is initially created with the default parameters for
        the database engine used by the DB instance. To provide custom values for any of the parameters, you must modify
        the group after creating it using ModifyDBParameterGroup. Once you've created a DB parameter group, you need to
        associate it with your DB instance using ModifyDBInstance. When you associate a new DB parameter group with a
        running DB instance, you need to reboot the DB instance without failover for the new DB parameter group and
        associated settings to take effect. After you create a DB parameter group, you should wait at least 5 minutes
        before creating your first DB instance that uses that DB parameter group as the default parameter group. This
        allows Amazon Neptune to fully complete the create action before the parameter group is used as the default for
        a new DB instance. This is especially important for parameters that are critical when creating the default
        database for a DB instance, such as the character set for the default database defined by the
        character_set_database parameter. You can use the Parameter Groups option of the Amazon Neptune console or the
        Descr

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateDBParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateDbParameterGroupRequest | ActionCreateDbParameterGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_db_parameter_group_error_mapper,
            request_options=request_options,
        )

    def delete_db_parameter_group(
        self,
        body: ActionDeleteDbParameterGroupRequest | ActionDeleteDbParameterGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDbParameterGroupErrorBody]:
        """Deletes a specified DBParameterGroup. The DBParameterGroup to be deleted can't be associated with any DB
        instances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteDBParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteDbParameterGroupRequest | ActionDeleteDbParameterGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_db_parameter_group_error_mapper,
            request_options=request_options,
        )

    def describe_db_parameter_groups(
        self,
        body: ActionDescribeDbParameterGroupsRequest | ActionDescribeDbParameterGroupsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDbParameterGroupsErrorBody]:
        """Returns a list of DBParameterGroup descriptions. If a DBParameterGroupName is specified, the list will
        contain only the description of the specified DB parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBParameterGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeDbParameterGroupsRequest | ActionDescribeDbParameterGroupsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_db_parameter_groups_error_mapper,
            request_options=request_options,
        )

    def modify_db_parameter_group(
        self,
        body: ActionModifyDbParameterGroupRequest | ActionModifyDbParameterGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyDbParameterGroupErrorBody]:
        """Modifies the parameters of a DB parameter group. To modify more than one parameter, submit a list of the
        following: ParameterName, ParameterValue, and ApplyMethod. A maximum of 20 parameters can be modified in a
        single request. Changes to dynamic parameters are applied immediately. Changes to static parameters require a
        reboot without failover to the DB instance associated with the parameter group before the change can take
        effect. After you modify a DB parameter group, you should wait at least 5 minutes before creating your first DB
        instance that uses that DB parameter group as the default parameter group. This allows Amazon Neptune to fully
        complete the modify action before the parameter group is used as the default for a new DB instance. This is
        especially important for parameters that are critical when creating the default database for a DB instance, such
        as the character set for the default database defined by the character_set_database parameter. You can use the
        Parameter Groups option of the Amazon Neptune console or the DescribeDBParameters command to verify that your DB
        parameter group has been created or modified.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyDBParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyDbParameterGroupRequest | ActionModifyDbParameterGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_db_parameter_group_error_mapper,
            request_options=request_options,
        )

    def reset_db_parameter_group(
        self,
        body: ActionResetDbParameterGroupRequest | ActionResetDbParameterGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ResetDbParameterGroupErrorBody]:
        """Modifies the parameters of a DB parameter group to the engine/system default value. To reset specific
        parameters, provide a list of the following: ParameterName and ApplyMethod. To reset the entire DB parameter
        group, specify the DBParameterGroup name and ResetAllParameters parameters. When resetting the entire group,
        dynamic parameters are updated immediately and static parameters are set to pending-reboot to take effect on the
        next DB instance restart or RebootDBInstance request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ResetDBParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionResetDbParameterGroupRequest | ActionResetDbParameterGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=reset_db_parameter_group_error_mapper,
            request_options=request_options,
        )


class AsyncDbParameterGroupApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_db_parameter_group(
        self,
        body: ActionCreateDbParameterGroupRequest | ActionCreateDbParameterGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateDbParameterGroupErrorBody]:
        """Creates a new DB parameter group. A DB parameter group is initially created with the default parameters for
        the database engine used by the DB instance. To provide custom values for any of the parameters, you must modify
        the group after creating it using ModifyDBParameterGroup. Once you've created a DB parameter group, you need to
        associate it with your DB instance using ModifyDBInstance. When you associate a new DB parameter group with a
        running DB instance, you need to reboot the DB instance without failover for the new DB parameter group and
        associated settings to take effect. After you create a DB parameter group, you should wait at least 5 minutes
        before creating your first DB instance that uses that DB parameter group as the default parameter group. This
        allows Amazon Neptune to fully complete the create action before the parameter group is used as the default for
        a new DB instance. This is especially important for parameters that are critical when creating the default
        database for a DB instance, such as the character set for the default database defined by the
        character_set_database parameter. You can use the Parameter Groups option of the Amazon Neptune console or the
        Descr

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateDBParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateDbParameterGroupRequest | ActionCreateDbParameterGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_db_parameter_group_error_mapper,
            request_options=request_options,
        )

    async def delete_db_parameter_group(
        self,
        body: ActionDeleteDbParameterGroupRequest | ActionDeleteDbParameterGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDbParameterGroupErrorBody]:
        """Deletes a specified DBParameterGroup. The DBParameterGroup to be deleted can't be associated with any DB
        instances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteDBParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteDbParameterGroupRequest | ActionDeleteDbParameterGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_db_parameter_group_error_mapper,
            request_options=request_options,
        )

    async def describe_db_parameter_groups(
        self,
        body: ActionDescribeDbParameterGroupsRequest | ActionDescribeDbParameterGroupsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDbParameterGroupsErrorBody]:
        """Returns a list of DBParameterGroup descriptions. If a DBParameterGroupName is specified, the list will
        contain only the description of the specified DB parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBParameterGroups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeDbParameterGroupsRequest | ActionDescribeDbParameterGroupsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_db_parameter_groups_error_mapper,
            request_options=request_options,
        )

    async def modify_db_parameter_group(
        self,
        body: ActionModifyDbParameterGroupRequest | ActionModifyDbParameterGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyDbParameterGroupErrorBody]:
        """Modifies the parameters of a DB parameter group. To modify more than one parameter, submit a list of the
        following: ParameterName, ParameterValue, and ApplyMethod. A maximum of 20 parameters can be modified in a
        single request. Changes to dynamic parameters are applied immediately. Changes to static parameters require a
        reboot without failover to the DB instance associated with the parameter group before the change can take
        effect. After you modify a DB parameter group, you should wait at least 5 minutes before creating your first DB
        instance that uses that DB parameter group as the default parameter group. This allows Amazon Neptune to fully
        complete the modify action before the parameter group is used as the default for a new DB instance. This is
        especially important for parameters that are critical when creating the default database for a DB instance, such
        as the character set for the default database defined by the character_set_database parameter. You can use the
        Parameter Groups option of the Amazon Neptune console or the DescribeDBParameters command to verify that your DB
        parameter group has been created or modified.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyDBParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyDbParameterGroupRequest | ActionModifyDbParameterGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_db_parameter_group_error_mapper,
            request_options=request_options,
        )

    async def reset_db_parameter_group(
        self,
        body: ActionResetDbParameterGroupRequest | ActionResetDbParameterGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ResetDbParameterGroupErrorBody]:
        """Modifies the parameters of a DB parameter group to the engine/system default value. To reset specific
        parameters, provide a list of the following: ParameterName and ApplyMethod. To reset the entire DB parameter
        group, specify the DBParameterGroup name and ResetAllParameters parameters. When resetting the entire group,
        dynamic parameters are updated immediately and static parameters are set to pending-reboot to take effect on the
        next DB instance restart or RebootDBInstance request.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ResetDBParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionResetDbParameterGroupRequest | ActionResetDbParameterGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=reset_db_parameter_group_error_mapper,
            request_options=request_options,
        )
