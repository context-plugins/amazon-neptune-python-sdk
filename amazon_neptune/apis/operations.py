from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    async_json_decoder,
    empty_response,
    form_body,
    json_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.add_source_identifier_to_subscription_error import (
    AddSourceIdentifierToSubscriptionErrorBody,
    add_source_identifier_to_subscription_error_mapper,
)
from ..errors.cancel_index_rebuild_error import CancelIndexRebuildErrorBody, cancel_index_rebuild_error_mapper
from ..errors.copy_db_cluster_parameter_group_error import (
    CopyDbClusterParameterGroupErrorBody,
    copy_db_cluster_parameter_group_error_mapper,
)
from ..errors.copy_db_cluster_snapshot_error import (
    CopyDbClusterSnapshotErrorBody,
    copy_db_cluster_snapshot_error_mapper,
)
from ..errors.copy_db_parameter_group_error import CopyDbParameterGroupErrorBody, copy_db_parameter_group_error_mapper
from ..errors.delete_db_subnet_group_error import DeleteDbSubnetGroupErrorBody, delete_db_subnet_group_error_mapper
from ..errors.delete_propertygraph_statistics_error import (
    DeletePropertygraphStatisticsErrorBody,
    delete_propertygraph_statistics_error_mapper,
)
from ..errors.describe_db_cluster_parameters_error import (
    DescribeDbClusterParametersErrorBody,
    describe_db_cluster_parameters_error_mapper,
)
from ..errors.describe_db_cluster_snapshot_attributes_error import (
    DescribeDbClusterSnapshotAttributesErrorBody,
    describe_db_cluster_snapshot_attributes_error_mapper,
)
from ..errors.describe_db_parameters_error import DescribeDbParametersErrorBody, describe_db_parameters_error_mapper
from ..errors.describe_valid_db_instance_modifications_error import (
    DescribeValidDbInstanceModificationsErrorBody,
    describe_valid_db_instance_modifications_error_mapper,
)
from ..errors.execute_fast_reset_error import ExecuteFastResetErrorBody, execute_fast_reset_error_mapper
from ..errors.failover_db_cluster_error import FailoverDbClusterErrorBody, failover_db_cluster_error_mapper
from ..errors.failover_global_cluster_error import FailoverGlobalClusterErrorBody, failover_global_cluster_error_mapper
from ..errors.get_graph_summary_error import GetGraphSummaryErrorBody, get_graph_summary_error_mapper
from ..errors.get_propertygraph_summary_error import (
    GetPropertygraphSummaryErrorBody,
    get_propertygraph_summary_error_mapper,
)
from ..errors.get_rdf_graph_summary_error import GetRdfGraphSummaryErrorBody, get_rdf_graph_summary_error_mapper
from ..errors.modify_db_cluster_snapshot_attribute_error import (
    ModifyDbClusterSnapshotAttributeErrorBody,
    modify_db_cluster_snapshot_attribute_error_mapper,
)
from ..errors.modify_db_subnet_group_error import ModifyDbSubnetGroupErrorBody, modify_db_subnet_group_error_mapper
from ..errors.promote_read_replica_db_cluster_error import (
    PromoteReadReplicaDbClusterErrorBody,
    promote_read_replica_db_cluster_error_mapper,
)
from ..errors.reboot_db_instance_error import RebootDbInstanceErrorBody, reboot_db_instance_error_mapper
from ..errors.remove_from_global_cluster_error import (
    RemoveFromGlobalClusterErrorBody,
    remove_from_global_cluster_error_mapper,
)
from ..errors.remove_source_identifier_from_subscription_error import (
    RemoveSourceIdentifierFromSubscriptionErrorBody,
    remove_source_identifier_from_subscription_error_mapper,
)
from ..errors.remove_tags_from_resource_error import (
    RemoveTagsFromResourceErrorBody,
    remove_tags_from_resource_error_mapper,
)
from ..errors.start_graph_error import StartGraphErrorBody, start_graph_error_mapper
from ..errors.stop_graph_error import StopGraphErrorBody, stop_graph_error_mapper
from ..errors.switchover_global_cluster_error import (
    SwitchoverGlobalClusterErrorBody,
    switchover_global_cluster_error_mapper,
)
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..models.action_add_source_identifier_to_subscription_request import (
    ActionAddSourceIdentifierToSubscriptionRequest,
    ActionAddSourceIdentifierToSubscriptionRequestDict,
)
from ..models.action_copy_db_cluster_parameter_group_request import (
    ActionCopyDbClusterParameterGroupRequest,
    ActionCopyDbClusterParameterGroupRequestDict,
)
from ..models.action_copy_db_cluster_snapshot_request import (
    ActionCopyDbClusterSnapshotRequest,
    ActionCopyDbClusterSnapshotRequestDict,
)
from ..models.action_copy_db_parameter_group_request import (
    ActionCopyDbParameterGroupRequest,
    ActionCopyDbParameterGroupRequestDict,
)
from ..models.action_delete_db_subnet_group_request import (
    ActionDeleteDbSubnetGroupRequest,
    ActionDeleteDbSubnetGroupRequestDict,
)
from ..models.action_describe_db_cluster_parameters_request import (
    ActionDescribeDbClusterParametersRequest,
    ActionDescribeDbClusterParametersRequestDict,
)
from ..models.action_describe_db_cluster_snapshot_attributes_request import (
    ActionDescribeDbClusterSnapshotAttributesRequest,
    ActionDescribeDbClusterSnapshotAttributesRequestDict,
)
from ..models.action_describe_db_parameters_request import (
    ActionDescribeDbParametersRequest,
    ActionDescribeDbParametersRequestDict,
)
from ..models.action_describe_engine_default_cluster_parameters_request import (
    ActionDescribeEngineDefaultClusterParametersRequest,
    ActionDescribeEngineDefaultClusterParametersRequestDict,
)
from ..models.action_describe_engine_default_parameters_request import (
    ActionDescribeEngineDefaultParametersRequest,
    ActionDescribeEngineDefaultParametersRequestDict,
)
from ..models.action_describe_event_categories_request import (
    ActionDescribeEventCategoriesRequest,
    ActionDescribeEventCategoriesRequestDict,
)
from ..models.action_describe_orderable_db_instance_options_request import (
    ActionDescribeOrderableDbInstanceOptionsRequest,
    ActionDescribeOrderableDbInstanceOptionsRequestDict,
)
from ..models.action_describe_valid_db_instance_modifications_request import (
    ActionDescribeValidDbInstanceModificationsRequest,
    ActionDescribeValidDbInstanceModificationsRequestDict,
)
from ..models.action_failover_db_cluster_request import (
    ActionFailoverDbClusterRequest,
    ActionFailoverDbClusterRequestDict,
)
from ..models.action_failover_global_cluster_request import (
    ActionFailoverGlobalClusterRequest,
    ActionFailoverGlobalClusterRequestDict,
)
from ..models.action_modify_db_cluster_snapshot_attribute_request import (
    ActionModifyDbClusterSnapshotAttributeRequest,
    ActionModifyDbClusterSnapshotAttributeRequestDict,
)
from ..models.action_modify_db_subnet_group_request import (
    ActionModifyDbSubnetGroupRequest,
    ActionModifyDbSubnetGroupRequestDict,
)
from ..models.action_promote_read_replica_db_cluster_request import (
    ActionPromoteReadReplicaDbClusterRequest,
    ActionPromoteReadReplicaDbClusterRequestDict,
)
from ..models.action_reboot_db_instance_request import ActionRebootDbInstanceRequest, ActionRebootDbInstanceRequestDict
from ..models.action_remove_from_global_cluster_request import (
    ActionRemoveFromGlobalClusterRequest,
    ActionRemoveFromGlobalClusterRequestDict,
)
from ..models.action_remove_source_identifier_from_subscription_request import (
    ActionRemoveSourceIdentifierFromSubscriptionRequest,
    ActionRemoveSourceIdentifierFromSubscriptionRequestDict,
)
from ..models.action_remove_tags_from_resource_request import (
    ActionRemoveTagsFromResourceRequest,
    ActionRemoveTagsFromResourceRequestDict,
)
from ..models.action_switchover_global_cluster_request import (
    ActionSwitchoverGlobalClusterRequest,
    ActionSwitchoverGlobalClusterRequestDict,
)
from ..models.cancel_index_rebuild_output import CancelIndexRebuildOutput
from ..models.delete_propertygraph_statistics_output import DeletePropertygraphStatisticsOutput
from ..models.enums.mode import ModeOrStr
from ..models.enums.mode_variant_vcfqqe import ModeVariantVcfqqeOrStr
from ..models.execute_fast_reset_output import ExecuteFastResetOutput
from ..models.get_graph_summary_output import GetGraphSummaryOutput
from ..models.get_propertygraph_summary_output import GetPropertygraphSummaryOutput
from ..models.get_rdf_graph_summary_output import GetRdfGraphSummaryOutput
from ..models.start_graph_output import StartGraphOutput
from ..models.stop_graph_output import StopGraphOutput
from ..models.system_request import SystemRequest, SystemRequestDict
from ..models.tags_request import TagsRequest, TagsRequestDict
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def add_source_identifier_to_subscription(
        self,
        body: ActionAddSourceIdentifierToSubscriptionRequest | ActionAddSourceIdentifierToSubscriptionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds a source identifier to an existing event notification subscription.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: SourceNotFoundFault; SubscriptionNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.add_source_identifier_to_subscription(body, request_options=request_options)
        )

    def cancel_index_rebuild(
        self, rebuild_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> CancelIndexRebuildOutput:
        """Cancels an in-progress index rebuild operation. When invoking this operation in a Neptune cluster that has
        IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the
        neptune-db:CancelIndexRebuild IAM action in that cluster.

        Args:
            rebuild_id: The unique identifier of the index rebuild job to cancel.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException CancelledByMaintenanceException; CancelledByUserException;
                InternalFailureException; ServerShutdownException ClientTimeoutException ConstraintViolationException;
                IllegalArgumentException; InvalidArgumentException; InvalidParameterException;
                PreconditionsFailedException; ReadOnlyViolationException; UnsupportedOperationException;
                ValidationException MethodNotAllowedException TooManyRequestsException ``error`` is
                ``ConstraintViolationException | NeptuneDbAccessDeniedException | MethodNotAllowedException |
                ClientTimeoutException | TooManyRequestsException | CancelledByMaintenanceException | RawError``."""
        return unwrap(self._with_raw_response.cancel_index_rebuild(rebuild_id, request_options=request_options))

    def copy_db_cluster_parameter_group(
        self,
        body: ActionCopyDbClusterParameterGroupRequest | ActionCopyDbClusterParameterGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Copies the specified DB cluster parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupAlreadyExistsFault; DBParameterGroupQuotaExceededFault
                DBParameterGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.copy_db_cluster_parameter_group(body, request_options=request_options))

    def copy_db_cluster_snapshot(
        self,
        body: ActionCopyDbClusterSnapshotRequest | ActionCopyDbClusterSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Copies a snapshot of a DB cluster. To copy a DB cluster snapshot from a shared manual DB cluster snapshot,
        SourceDBClusterSnapshotIdentifier must be the Amazon Resource Name (ARN) of the shared DB cluster snapshot.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterSnapshotAlreadyExistsFault; InvalidDBClusterSnapshotStateFault;
                InvalidDBClusterStateFault; KMSKeyNotAccessibleFault; SnapshotQuotaExceededFault
                DBClusterSnapshotNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.copy_db_cluster_snapshot(body, request_options=request_options))

    def copy_db_parameter_group(
        self,
        body: ActionCopyDbParameterGroupRequest | ActionCopyDbParameterGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Copies the specified DB parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupAlreadyExistsFault; DBParameterGroupQuotaExceededFault
                DBParameterGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.copy_db_parameter_group(body, request_options=request_options))

    def delete_db_subnet_group(
        self,
        body: ActionDeleteDbSubnetGroupRequest | ActionDeleteDbSubnetGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a DB subnet group. The specified database subnet group must not be associated with any DB instances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBSubnetGroupNotFoundFault InvalidDBSubnetGroupStateFault; InvalidDBSubnetStateFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_db_subnet_group(body, request_options=request_options))

    def delete_propertygraph_statistics(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> DeletePropertygraphStatisticsOutput:
        """Deletes statistics for Gremlin and openCypher (property graph) data. When invoking this operation in a
        Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy
        attached that allows the neptune-db:DeleteStatistics IAM action in that cluster.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException; ConstraintViolationException; IllegalArgumentException;
                InvalidArgumentException; InvalidParameterException; MissingParameterException;
                PreconditionsFailedException; ReadOnlyViolationException; StatisticsNotAvailableException;
                UnsupportedOperationException ClientTimeoutException TooManyRequestsException ``error`` is
                ``BadRequestException | NeptuneDbAccessDeniedException | ClientTimeoutException |
                TooManyRequestsException | RawError``."""
        return unwrap(self._with_raw_response.delete_propertygraph_statistics(request_options=request_options))

    def describe_db_cluster_parameters(
        self,
        body: ActionDescribeDbClusterParametersRequest | ActionDescribeDbClusterParametersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the detailed parameter list for a particular DB cluster parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_db_cluster_parameters(body, request_options=request_options))

    def describe_db_cluster_snapshot_attributes(
        self,
        body: ActionDescribeDbClusterSnapshotAttributesRequest | ActionDescribeDbClusterSnapshotAttributesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of DB cluster snapshot attribute names and values for a manual DB cluster snapshot. When
        sharing snapshots with other Amazon accounts, DescribeDBClusterSnapshotAttributes returns the restore attribute
        and a list of IDs for the Amazon accounts that are authorized to copy or restore the manual DB cluster snapshot.
        If all is included in the list of values for the restore attribute, then the manual DB cluster snapshot is
        public and can be copied or restored by all Amazon accounts. To add or remove access for an Amazon account to
        copy or restore a manual DB cluster snapshot, or to make the manual DB cluster snapshot public or private, use
        the ModifyDBClusterSnapshotAttribute API action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterSnapshotNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_db_cluster_snapshot_attributes(body, request_options=request_options)
        )

    def describe_db_parameters(
        self,
        body: ActionDescribeDbParametersRequest | ActionDescribeDbParametersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the detailed parameter list for a particular DB parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_db_parameters(body, request_options=request_options))

    def describe_engine_default_cluster_parameters(
        self,
        body: (
            ActionDescribeEngineDefaultClusterParametersRequest
            | ActionDescribeEngineDefaultClusterParametersRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the default engine and system parameter information for the cluster database engine.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_engine_default_cluster_parameters(body, request_options=request_options)
        )

    def describe_engine_default_parameters(
        self,
        body: ActionDescribeEngineDefaultParametersRequest | ActionDescribeEngineDefaultParametersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the default engine and system parameter information for the specified database engine.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_engine_default_parameters(body, request_options=request_options))

    def describe_event_categories(
        self,
        body: ActionDescribeEventCategoriesRequest | ActionDescribeEventCategoriesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Displays a list of categories for all event source types, or, if specified, for a specified source type.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_event_categories(body, request_options=request_options))

    def describe_orderable_db_instance_options(
        self,
        body: ActionDescribeOrderableDbInstanceOptionsRequest | ActionDescribeOrderableDbInstanceOptionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of orderable DB instance options for the specified engine.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_orderable_db_instance_options(body, request_options=request_options)
        )

    def describe_valid_db_instance_modifications(
        self,
        body: ActionDescribeValidDbInstanceModificationsRequest | ActionDescribeValidDbInstanceModificationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """You can call DescribeValidDBInstanceModifications to learn what modifications you can make to your DB
        instance. You can use this information when you call ModifyDBInstance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBInstanceNotFoundFault InvalidDBInstanceStateFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_valid_db_instance_modifications(body, request_options=request_options)
        )

    def execute_fast_reset(
        self,
        *,
        body: SystemRequest | SystemRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ExecuteFastResetOutput:
        """The fast reset REST API lets you reset a Neptune graph quicky and easily, removing all of its data. Neptune
        fast reset is a two-step process. First you call ExecuteFastReset with action set to initiateDatabaseReset. This
        returns a UUID token which you then include when calling ExecuteFastReset again with action set to
        performDatabaseReset. See Empty an Amazon Neptune DB cluster using the fast reset API. When invoking this
        operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must
        have a policy attached that allows the neptune-db:ResetDatabase IAM action in that cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientTimeoutException ConstraintViolationException;
                IllegalArgumentException; InvalidArgumentException; InvalidParameterException;
                MissingParameterException; PreconditionsFailedException; ReadOnlyViolationException;
                UnsupportedOperationException MethodNotAllowedException ServerShutdownException TooManyRequestsException
                ``error`` is ``ConstraintViolationException | NeptuneDbAccessDeniedException | MethodNotAllowedException
                | ClientTimeoutException | TooManyRequestsException | ServerShutdownException | RawError``."""
        return unwrap(self._with_raw_response.execute_fast_reset(body=body, request_options=request_options))

    def failover_db_cluster(
        self,
        body: ActionFailoverDbClusterRequest | ActionFailoverDbClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Forces a failover for a DB cluster. A failover for a DB cluster promotes one of the Read Replicas (read-only
        instances) in the DB cluster to be the primary instance (the cluster writer). Amazon Neptune will automatically
        fail over to a Read Replica, if one exists, when the primary instance fails. You can force a failover when you
        want to simulate a failure of a primary instance for testing. Because each instance in a DB cluster has its own
        endpoint address, you will need to clean up and re-establish any existing connections that use those endpoint
        addresses when the failover is complete.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault InvalidDBClusterStateFault; InvalidDBInstanceStateFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.failover_db_cluster(body, request_options=request_options))

    def failover_global_cluster(
        self,
        body: ActionFailoverGlobalClusterRequest | ActionFailoverGlobalClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Initiates the failover process for a Neptune global database. A failover for a Neptune global database
        promotes one of secondary read-only DB clusters to be the primary DB cluster and demotes the primary DB cluster
        to being a secondary (read-only) DB cluster. In other words, the role of the current primary DB cluster and the
        selected target secondary DB cluster are switched. The selected secondary DB cluster assumes full read/write
        capabilities for the Neptune global database. This action applies only to Neptune global databases. This action
        is only intended for use on healthy Neptune global databases with healthy Neptune DB clusters and no region-wide
        outages, to test disaster recovery scenarios or to reconfigure the global database topology.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault; GlobalClusterNotFoundFault InvalidDBClusterStateFault;
                InvalidGlobalClusterStateFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.failover_global_cluster(body, request_options=request_options))

    def get_graph_summary(
        self,
        graph_identifier: str,
        *,
        mode: ModeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetGraphSummaryOutput:
        """Gets a graph summary for a property graph.

        Args:
            graph_identifier: The unique identifier of the Neptune Analytics graph.
            mode: The summary mode can take one of two values: basic (the default), and detailed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationExceptionAmazonNeptuneExporttasksApi |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.get_graph_summary(graph_identifier, mode=mode, request_options=request_options)
        )

    def get_propertygraph_summary(
        self, *, mode: ModeVariantVcfqqeOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> GetPropertygraphSummaryOutput:
        """Gets a graph summary for a property graph. When invoking this operation in a Neptune cluster that has IAM
        authentication enabled, the IAM user or role making the request must have a policy attached that allows the
        neptune-db:GetGraphSummary IAM action in that cluster.

        Args:
            mode: Mode can take one of two values: BASIC (the default), and DETAILED.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException; ConstraintViolationException; IllegalArgumentException;
                InvalidArgumentException; InvalidParameterException; MissingParameterException;
                PreconditionsFailedException; ReadOnlyViolationException; StatisticsNotAvailableException;
                UnsupportedOperationException ClientTimeoutException TooManyRequestsException ``error`` is
                ``BadRequestException | NeptuneDbAccessDeniedException | ClientTimeoutException |
                TooManyRequestsException | RawError``."""
        return unwrap(self._with_raw_response.get_propertygraph_summary(mode=mode, request_options=request_options))

    def get_rdf_graph_summary(
        self, *, mode: ModeVariantVcfqqeOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> GetRdfGraphSummaryOutput:
        """Gets a graph summary for an RDF graph. When invoking this operation in a Neptune cluster that has IAM
        authentication enabled, the IAM user or role making the request must have a policy attached that allows the
        neptune-db:GetGraphSummary IAM action in that cluster.

        Args:
            mode: Mode can take one of two values: BASIC (the default), and DETAILED.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException; ConstraintViolationException; IllegalArgumentException;
                InvalidArgumentException; InvalidParameterException; MissingParameterException;
                PreconditionsFailedException; ReadOnlyViolationException; StatisticsNotAvailableException;
                UnsupportedOperationException ClientTimeoutException TooManyRequestsException ``error`` is
                ``BadRequestException | NeptuneDbAccessDeniedException | ClientTimeoutException |
                TooManyRequestsException | RawError``."""
        return unwrap(self._with_raw_response.get_rdf_graph_summary(mode=mode, request_options=request_options))

    def modify_db_cluster_snapshot_attribute(
        self,
        body: ActionModifyDbClusterSnapshotAttributeRequest | ActionModifyDbClusterSnapshotAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds an attribute and values to, or removes an attribute and values from, a manual DB cluster snapshot. To
        share a manual DB cluster snapshot with other Amazon accounts, specify restore as the AttributeName and use the
        ValuesToAdd parameter to add a list of IDs of the Amazon accounts that are authorized to restore the manual DB
        cluster snapshot. Use the value all to make the manual DB cluster snapshot public, which means that it can be
        copied or restored by all Amazon accounts. Do not add the all value for any manual DB cluster snapshots that
        contain private information that you don't want available to all Amazon accounts. If a manual DB cluster
        snapshot is encrypted, it can be shared, but only by specifying a list of authorized Amazon account IDs for the
        ValuesToAdd parameter. You can't use all as a value for that parameter in this case. To view which Amazon
        accounts have access to copy or restore a manual DB cluster snapshot, or whether a manual DB cluster snapshot
        public or private, use the DescribeDBClusterSnapshotAttributes API action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterSnapshotNotFoundFault InvalidDBClusterSnapshotStateFault;
                SharedSnapshotQuotaExceededFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.modify_db_cluster_snapshot_attribute(body, request_options=request_options)
        )

    def modify_db_subnet_group(
        self,
        body: ActionModifyDbSubnetGroupRequest | ActionModifyDbSubnetGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies an existing DB subnet group. DB subnet groups must contain at least one subnet in at least two AZs
        in the Amazon Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBSubnetGroupDoesNotCoverEnoughAZs; DBSubnetQuotaExceededFault; InvalidSubnet; SubnetAlreadyInUse
                DBSubnetGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_db_subnet_group(body, request_options=request_options))

    def promote_read_replica_db_cluster(
        self,
        body: ActionPromoteReadReplicaDbClusterRequest | ActionPromoteReadReplicaDbClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Not supported.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault InvalidDBClusterStateFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.promote_read_replica_db_cluster(body, request_options=request_options))

    def reboot_db_instance(
        self,
        body: ActionRebootDbInstanceRequest | ActionRebootDbInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """You might need to reboot your DB instance, usually for maintenance reasons. For example, if you make certain
        modifications, or if you change the DB parameter group associated with the DB instance, you must reboot the
        instance for the changes to take effect. Rebooting a DB instance restarts the database engine service. Rebooting
        a DB instance results in a momentary outage, during which the DB instance status is set to rebooting.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBInstanceNotFoundFault InvalidDBInstanceStateFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.reboot_db_instance(body, request_options=request_options))

    def remove_from_global_cluster(
        self,
        body: ActionRemoveFromGlobalClusterRequest | ActionRemoveFromGlobalClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Detaches a Neptune DB cluster from a Neptune global database. A secondary cluster becomes a normal standalone
        cluster with read-write capability instead of being read-only, and no longer receives data from the primary
        cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault; GlobalClusterNotFoundFault InvalidGlobalClusterStateFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.remove_from_global_cluster(body, request_options=request_options))

    def remove_source_identifier_from_subscription(
        self,
        body: (
            ActionRemoveSourceIdentifierFromSubscriptionRequest
            | ActionRemoveSourceIdentifierFromSubscriptionRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes a source identifier from an existing event notification subscription.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: SourceNotFoundFault; SubscriptionNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.remove_source_identifier_from_subscription(body, request_options=request_options)
        )

    def remove_tags_from_resource(
        self,
        body: ActionRemoveTagsFromResourceRequest | ActionRemoveTagsFromResourceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes metadata tags from an Amazon Neptune resource.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault; DBInstanceNotFoundFault; DBSnapshotNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.remove_tags_from_resource(body, request_options=request_options))

    def start_graph(
        self, graph_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> StartGraphOutput:
        """Starts the specific graph.

        Args:
            graph_identifier: The unique identifier of the Neptune Analytics graph.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationExceptionAmazonNeptuneExporttasksApi |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.start_graph(graph_identifier, request_options=request_options))

    def stop_graph(
        self, graph_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> StopGraphOutput:
        """Stops the specific graph.

        Args:
            graph_identifier: The unique identifier of the Neptune Analytics graph.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationExceptionAmazonNeptuneExporttasksApi |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.stop_graph(graph_identifier, request_options=request_options))

    def switchover_global_cluster(
        self,
        body: ActionSwitchoverGlobalClusterRequest | ActionSwitchoverGlobalClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Switches over the specified secondary DB cluster to be the new primary DB cluster in the global database
        cluster. Switchover operations were previously called "managed planned failovers." Promotes the specified
        secondary cluster to assume full read/write capabilities and demotes the current primary cluster to a secondary
        (read-only) cluster, maintaining the original replication topology. All secondary clusters are synchronized with
        the primary at the beginning of the process so the new primary continues operations for the global database
        without losing any data. Your database is unavailable for a short time while the primary and selected secondary
        clusters are assuming their new roles. This operation is intended for controlled environments, for operations
        such as "regional rotation" or to fall back to the original primary after a global database failover.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault; GlobalClusterNotFoundFault InvalidDBClusterStateFault;
                InvalidGlobalClusterStateFault ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.switchover_global_cluster(body, request_options=request_options))

    def tag_resource(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Adds tags to the specified resource.

        Args:
            resource_arn: ARN of the resource for which tags need to be added.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationExceptionAmazonNeptuneExporttasksApi | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.tag_resource(resource_arn, body=body, request_options=request_options))

    def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Removes the specified tags from the specified resource.

        Args:
            resource_arn: ARN of the resource whose tag needs to be removed.
            tag_keys: Tag keys for the tags to be removed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationExceptionAmazonNeptuneExporttasksApi | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.untag_resource(resource_arn, tag_keys, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def add_source_identifier_to_subscription(
        self,
        body: ActionAddSourceIdentifierToSubscriptionRequest | ActionAddSourceIdentifierToSubscriptionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds a source identifier to an existing event notification subscription.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: SourceNotFoundFault; SubscriptionNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.add_source_identifier_to_subscription(body, request_options=request_options)
        )

    async def cancel_index_rebuild(
        self, rebuild_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CancelIndexRebuildOutput:
        """Cancels an in-progress index rebuild operation. When invoking this operation in a Neptune cluster that has
        IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the
        neptune-db:CancelIndexRebuild IAM action in that cluster.

        Args:
            rebuild_id: The unique identifier of the index rebuild job to cancel.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException CancelledByMaintenanceException; CancelledByUserException;
                InternalFailureException; ServerShutdownException ClientTimeoutException ConstraintViolationException;
                IllegalArgumentException; InvalidArgumentException; InvalidParameterException;
                PreconditionsFailedException; ReadOnlyViolationException; UnsupportedOperationException;
                ValidationException MethodNotAllowedException TooManyRequestsException ``error`` is
                ``ConstraintViolationException | NeptuneDbAccessDeniedException | MethodNotAllowedException |
                ClientTimeoutException | TooManyRequestsException | CancelledByMaintenanceException | RawError``."""
        return unwrap(await self._with_raw_response.cancel_index_rebuild(rebuild_id, request_options=request_options))

    async def copy_db_cluster_parameter_group(
        self,
        body: ActionCopyDbClusterParameterGroupRequest | ActionCopyDbClusterParameterGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Copies the specified DB cluster parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupAlreadyExistsFault; DBParameterGroupQuotaExceededFault
                DBParameterGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.copy_db_cluster_parameter_group(body, request_options=request_options)
        )

    async def copy_db_cluster_snapshot(
        self,
        body: ActionCopyDbClusterSnapshotRequest | ActionCopyDbClusterSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Copies a snapshot of a DB cluster. To copy a DB cluster snapshot from a shared manual DB cluster snapshot,
        SourceDBClusterSnapshotIdentifier must be the Amazon Resource Name (ARN) of the shared DB cluster snapshot.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterSnapshotAlreadyExistsFault; InvalidDBClusterSnapshotStateFault;
                InvalidDBClusterStateFault; KMSKeyNotAccessibleFault; SnapshotQuotaExceededFault
                DBClusterSnapshotNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.copy_db_cluster_snapshot(body, request_options=request_options))

    async def copy_db_parameter_group(
        self,
        body: ActionCopyDbParameterGroupRequest | ActionCopyDbParameterGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Copies the specified DB parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupAlreadyExistsFault; DBParameterGroupQuotaExceededFault
                DBParameterGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.copy_db_parameter_group(body, request_options=request_options))

    async def delete_db_subnet_group(
        self,
        body: ActionDeleteDbSubnetGroupRequest | ActionDeleteDbSubnetGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a DB subnet group. The specified database subnet group must not be associated with any DB instances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBSubnetGroupNotFoundFault InvalidDBSubnetGroupStateFault; InvalidDBSubnetStateFault ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.delete_db_subnet_group(body, request_options=request_options))

    async def delete_propertygraph_statistics(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DeletePropertygraphStatisticsOutput:
        """Deletes statistics for Gremlin and openCypher (property graph) data. When invoking this operation in a
        Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy
        attached that allows the neptune-db:DeleteStatistics IAM action in that cluster.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException; ConstraintViolationException; IllegalArgumentException;
                InvalidArgumentException; InvalidParameterException; MissingParameterException;
                PreconditionsFailedException; ReadOnlyViolationException; StatisticsNotAvailableException;
                UnsupportedOperationException ClientTimeoutException TooManyRequestsException ``error`` is
                ``BadRequestException | NeptuneDbAccessDeniedException | ClientTimeoutException |
                TooManyRequestsException | RawError``."""
        return unwrap(await self._with_raw_response.delete_propertygraph_statistics(request_options=request_options))

    async def describe_db_cluster_parameters(
        self,
        body: ActionDescribeDbClusterParametersRequest | ActionDescribeDbClusterParametersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the detailed parameter list for a particular DB cluster parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_db_cluster_parameters(body, request_options=request_options)
        )

    async def describe_db_cluster_snapshot_attributes(
        self,
        body: ActionDescribeDbClusterSnapshotAttributesRequest | ActionDescribeDbClusterSnapshotAttributesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of DB cluster snapshot attribute names and values for a manual DB cluster snapshot. When
        sharing snapshots with other Amazon accounts, DescribeDBClusterSnapshotAttributes returns the restore attribute
        and a list of IDs for the Amazon accounts that are authorized to copy or restore the manual DB cluster snapshot.
        If all is included in the list of values for the restore attribute, then the manual DB cluster snapshot is
        public and can be copied or restored by all Amazon accounts. To add or remove access for an Amazon account to
        copy or restore a manual DB cluster snapshot, or to make the manual DB cluster snapshot public or private, use
        the ModifyDBClusterSnapshotAttribute API action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterSnapshotNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_db_cluster_snapshot_attributes(body, request_options=request_options)
        )

    async def describe_db_parameters(
        self,
        body: ActionDescribeDbParametersRequest | ActionDescribeDbParametersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the detailed parameter list for a particular DB parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBParameterGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_db_parameters(body, request_options=request_options))

    async def describe_engine_default_cluster_parameters(
        self,
        body: (
            ActionDescribeEngineDefaultClusterParametersRequest
            | ActionDescribeEngineDefaultClusterParametersRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the default engine and system parameter information for the cluster database engine.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_engine_default_cluster_parameters(
                body, request_options=request_options
            ),
        )

    async def describe_engine_default_parameters(
        self,
        body: ActionDescribeEngineDefaultParametersRequest | ActionDescribeEngineDefaultParametersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the default engine and system parameter information for the specified database engine.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_engine_default_parameters(body, request_options=request_options)
        )

    async def describe_event_categories(
        self,
        body: ActionDescribeEventCategoriesRequest | ActionDescribeEventCategoriesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Displays a list of categories for all event source types, or, if specified, for a specified source type.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_event_categories(body, request_options=request_options))

    async def describe_orderable_db_instance_options(
        self,
        body: ActionDescribeOrderableDbInstanceOptionsRequest | ActionDescribeOrderableDbInstanceOptionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of orderable DB instance options for the specified engine.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_orderable_db_instance_options(body, request_options=request_options)
        )

    async def describe_valid_db_instance_modifications(
        self,
        body: ActionDescribeValidDbInstanceModificationsRequest | ActionDescribeValidDbInstanceModificationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """You can call DescribeValidDBInstanceModifications to learn what modifications you can make to your DB
        instance. You can use this information when you call ModifyDBInstance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBInstanceNotFoundFault InvalidDBInstanceStateFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_valid_db_instance_modifications(
                body, request_options=request_options
            ),
        )

    async def execute_fast_reset(
        self,
        *,
        body: SystemRequest | SystemRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ExecuteFastResetOutput:
        """The fast reset REST API lets you reset a Neptune graph quicky and easily, removing all of its data. Neptune
        fast reset is a two-step process. First you call ExecuteFastReset with action set to initiateDatabaseReset. This
        returns a UUID token which you then include when calling ExecuteFastReset again with action set to
        performDatabaseReset. See Empty an Amazon Neptune DB cluster using the fast reset API. When invoking this
        operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must
        have a policy attached that allows the neptune-db:ResetDatabase IAM action in that cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ClientTimeoutException ConstraintViolationException;
                IllegalArgumentException; InvalidArgumentException; InvalidParameterException;
                MissingParameterException; PreconditionsFailedException; ReadOnlyViolationException;
                UnsupportedOperationException MethodNotAllowedException ServerShutdownException TooManyRequestsException
                ``error`` is ``ConstraintViolationException | NeptuneDbAccessDeniedException | MethodNotAllowedException
                | ClientTimeoutException | TooManyRequestsException | ServerShutdownException | RawError``."""
        return unwrap(await self._with_raw_response.execute_fast_reset(body=body, request_options=request_options))

    async def failover_db_cluster(
        self,
        body: ActionFailoverDbClusterRequest | ActionFailoverDbClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Forces a failover for a DB cluster. A failover for a DB cluster promotes one of the Read Replicas (read-only
        instances) in the DB cluster to be the primary instance (the cluster writer). Amazon Neptune will automatically
        fail over to a Read Replica, if one exists, when the primary instance fails. You can force a failover when you
        want to simulate a failure of a primary instance for testing. Because each instance in a DB cluster has its own
        endpoint address, you will need to clean up and re-establish any existing connections that use those endpoint
        addresses when the failover is complete.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault InvalidDBClusterStateFault; InvalidDBInstanceStateFault ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.failover_db_cluster(body, request_options=request_options))

    async def failover_global_cluster(
        self,
        body: ActionFailoverGlobalClusterRequest | ActionFailoverGlobalClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Initiates the failover process for a Neptune global database. A failover for a Neptune global database
        promotes one of secondary read-only DB clusters to be the primary DB cluster and demotes the primary DB cluster
        to being a secondary (read-only) DB cluster. In other words, the role of the current primary DB cluster and the
        selected target secondary DB cluster are switched. The selected secondary DB cluster assumes full read/write
        capabilities for the Neptune global database. This action applies only to Neptune global databases. This action
        is only intended for use on healthy Neptune global databases with healthy Neptune DB clusters and no region-wide
        outages, to test disaster recovery scenarios or to reconfigure the global database topology.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault; GlobalClusterNotFoundFault InvalidDBClusterStateFault;
                InvalidGlobalClusterStateFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.failover_global_cluster(body, request_options=request_options))

    async def get_graph_summary(
        self,
        graph_identifier: str,
        *,
        mode: ModeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetGraphSummaryOutput:
        """Gets a graph summary for a property graph.

        Args:
            graph_identifier: The unique identifier of the Neptune Analytics graph.
            mode: The summary mode can take one of two values: basic (the default), and detailed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationExceptionAmazonNeptuneExporttasksApi |
                AccessDeniedException | ResourceNotFoundException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.get_graph_summary(
                graph_identifier, mode=mode, request_options=request_options
            ),
        )

    async def get_propertygraph_summary(
        self, *, mode: ModeVariantVcfqqeOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetPropertygraphSummaryOutput:
        """Gets a graph summary for a property graph. When invoking this operation in a Neptune cluster that has IAM
        authentication enabled, the IAM user or role making the request must have a policy attached that allows the
        neptune-db:GetGraphSummary IAM action in that cluster.

        Args:
            mode: Mode can take one of two values: BASIC (the default), and DETAILED.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException; ConstraintViolationException; IllegalArgumentException;
                InvalidArgumentException; InvalidParameterException; MissingParameterException;
                PreconditionsFailedException; ReadOnlyViolationException; StatisticsNotAvailableException;
                UnsupportedOperationException ClientTimeoutException TooManyRequestsException ``error`` is
                ``BadRequestException | NeptuneDbAccessDeniedException | ClientTimeoutException |
                TooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_propertygraph_summary(mode=mode, request_options=request_options)
        )

    async def get_rdf_graph_summary(
        self, *, mode: ModeVariantVcfqqeOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetRdfGraphSummaryOutput:
        """Gets a graph summary for an RDF graph. When invoking this operation in a Neptune cluster that has IAM
        authentication enabled, the IAM user or role making the request must have a policy attached that allows the
        neptune-db:GetGraphSummary IAM action in that cluster.

        Args:
            mode: Mode can take one of two values: BASIC (the default), and DETAILED.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException BadRequestException; ConstraintViolationException; IllegalArgumentException;
                InvalidArgumentException; InvalidParameterException; MissingParameterException;
                PreconditionsFailedException; ReadOnlyViolationException; StatisticsNotAvailableException;
                UnsupportedOperationException ClientTimeoutException TooManyRequestsException ``error`` is
                ``BadRequestException | NeptuneDbAccessDeniedException | ClientTimeoutException |
                TooManyRequestsException | RawError``."""
        return unwrap(await self._with_raw_response.get_rdf_graph_summary(mode=mode, request_options=request_options))

    async def modify_db_cluster_snapshot_attribute(
        self,
        body: ActionModifyDbClusterSnapshotAttributeRequest | ActionModifyDbClusterSnapshotAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds an attribute and values to, or removes an attribute and values from, a manual DB cluster snapshot. To
        share a manual DB cluster snapshot with other Amazon accounts, specify restore as the AttributeName and use the
        ValuesToAdd parameter to add a list of IDs of the Amazon accounts that are authorized to restore the manual DB
        cluster snapshot. Use the value all to make the manual DB cluster snapshot public, which means that it can be
        copied or restored by all Amazon accounts. Do not add the all value for any manual DB cluster snapshots that
        contain private information that you don't want available to all Amazon accounts. If a manual DB cluster
        snapshot is encrypted, it can be shared, but only by specifying a list of authorized Amazon account IDs for the
        ValuesToAdd parameter. You can't use all as a value for that parameter in this case. To view which Amazon
        accounts have access to copy or restore a manual DB cluster snapshot, or whether a manual DB cluster snapshot
        public or private, use the DescribeDBClusterSnapshotAttributes API action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterSnapshotNotFoundFault InvalidDBClusterSnapshotStateFault;
                SharedSnapshotQuotaExceededFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_db_cluster_snapshot_attribute(body, request_options=request_options)
        )

    async def modify_db_subnet_group(
        self,
        body: ActionModifyDbSubnetGroupRequest | ActionModifyDbSubnetGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies an existing DB subnet group. DB subnet groups must contain at least one subnet in at least two AZs
        in the Amazon Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBSubnetGroupDoesNotCoverEnoughAZs; DBSubnetQuotaExceededFault; InvalidSubnet; SubnetAlreadyInUse
                DBSubnetGroupNotFoundFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_db_subnet_group(body, request_options=request_options))

    async def promote_read_replica_db_cluster(
        self,
        body: ActionPromoteReadReplicaDbClusterRequest | ActionPromoteReadReplicaDbClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Not supported.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault InvalidDBClusterStateFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.promote_read_replica_db_cluster(body, request_options=request_options)
        )

    async def reboot_db_instance(
        self,
        body: ActionRebootDbInstanceRequest | ActionRebootDbInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """You might need to reboot your DB instance, usually for maintenance reasons. For example, if you make certain
        modifications, or if you change the DB parameter group associated with the DB instance, you must reboot the
        instance for the changes to take effect. Rebooting a DB instance restarts the database engine service. Rebooting
        a DB instance results in a momentary outage, during which the DB instance status is set to rebooting.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBInstanceNotFoundFault InvalidDBInstanceStateFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.reboot_db_instance(body, request_options=request_options))

    async def remove_from_global_cluster(
        self,
        body: ActionRemoveFromGlobalClusterRequest | ActionRemoveFromGlobalClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Detaches a Neptune DB cluster from a Neptune global database. A secondary cluster becomes a normal standalone
        cluster with read-write capability instead of being read-only, and no longer receives data from the primary
        cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault; GlobalClusterNotFoundFault InvalidGlobalClusterStateFault ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.remove_from_global_cluster(body, request_options=request_options))

    async def remove_source_identifier_from_subscription(
        self,
        body: (
            ActionRemoveSourceIdentifierFromSubscriptionRequest
            | ActionRemoveSourceIdentifierFromSubscriptionRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes a source identifier from an existing event notification subscription.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: SourceNotFoundFault; SubscriptionNotFoundFault ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.remove_source_identifier_from_subscription(
                body, request_options=request_options
            ),
        )

    async def remove_tags_from_resource(
        self,
        body: ActionRemoveTagsFromResourceRequest | ActionRemoveTagsFromResourceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes metadata tags from an Amazon Neptune resource.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault; DBInstanceNotFoundFault; DBSnapshotNotFoundFault ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.remove_tags_from_resource(body, request_options=request_options))

    async def start_graph(
        self, graph_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> StartGraphOutput:
        """Starts the specific graph.

        Args:
            graph_identifier: The unique identifier of the Neptune Analytics graph.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationExceptionAmazonNeptuneExporttasksApi |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.start_graph(graph_identifier, request_options=request_options))

    async def stop_graph(
        self, graph_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> StopGraphOutput:
        """Stops the specific graph.

        Args:
            graph_identifier: The unique identifier of the Neptune Analytics graph.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationExceptionAmazonNeptuneExporttasksApi |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.stop_graph(graph_identifier, request_options=request_options))

    async def switchover_global_cluster(
        self,
        body: ActionSwitchoverGlobalClusterRequest | ActionSwitchoverGlobalClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Switches over the specified secondary DB cluster to be the new primary DB cluster in the global database
        cluster. Switchover operations were previously called "managed planned failovers." Promotes the specified
        secondary cluster to assume full read/write capabilities and demotes the current primary cluster to a secondary
        (read-only) cluster, maintaining the original replication topology. All secondary clusters are synchronized with
        the primary at the beginning of the process so the new primary continues operations for the global database
        without losing any data. Your database is unavailable for a short time while the primary and selected secondary
        clusters are assuming their new roles. This operation is intended for controlled environments, for operations
        such as "regional rotation" or to fall back to the original primary after a global database failover.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DBClusterNotFoundFault; GlobalClusterNotFoundFault InvalidDBClusterStateFault;
                InvalidGlobalClusterStateFault ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.switchover_global_cluster(body, request_options=request_options))

    async def tag_resource(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Adds tags to the specified resource.

        Args:
            resource_arn: ARN of the resource for which tags need to be added.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationExceptionAmazonNeptuneExporttasksApi | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.tag_resource(resource_arn, body=body, request_options=request_options)
        )

    async def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Removes the specified tags from the specified resource.

        Args:
            resource_arn: ARN of the resource whose tag needs to be removed.
            tag_keys: Tag keys for the tags to be removed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ThrottlingException ValidationException
                ``error`` is ``ValidationExceptionAmazonNeptuneExporttasksApi | ResourceNotFoundException |
                ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.untag_resource(resource_arn, tag_keys, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_source_identifier_to_subscription(
        self,
        body: ActionAddSourceIdentifierToSubscriptionRequest | ActionAddSourceIdentifierToSubscriptionRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddSourceIdentifierToSubscriptionErrorBody]:
        """Adds a source identifier to an existing event notification subscription.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AddSourceIdentifierToSubscription"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionAddSourceIdentifierToSubscriptionRequest | ActionAddSourceIdentifierToSubscriptionRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=add_source_identifier_to_subscription_error_mapper,
            request_options=request_options,
        )

    def cancel_index_rebuild(
        self, rebuild_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CancelIndexRebuildOutput, CancelIndexRebuildErrorBody]:
        """Cancels an in-progress index rebuild operation. When invoking this operation in a Neptune cluster that has
        IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the
        neptune-db:CancelIndexRebuild IAM action in that cluster.

        Args:
            rebuild_id: The unique identifier of the index rebuild job to cancel.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_neptune_open_cypher_api(
                "/storage/indexes/rebuilds/{rebuildId}/cancel"
            ),
            path_params=[param[str]("rebuildId", rebuild_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CancelIndexRebuildOutput],
            error_mapper=cancel_index_rebuild_error_mapper,
            request_options=request_options,
        )

    def copy_db_cluster_parameter_group(
        self,
        body: ActionCopyDbClusterParameterGroupRequest | ActionCopyDbClusterParameterGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CopyDbClusterParameterGroupErrorBody]:
        """Copies the specified DB cluster parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CopyDBClusterParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCopyDbClusterParameterGroupRequest | ActionCopyDbClusterParameterGroupRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=copy_db_cluster_parameter_group_error_mapper,
            request_options=request_options,
        )

    def copy_db_cluster_snapshot(
        self,
        body: ActionCopyDbClusterSnapshotRequest | ActionCopyDbClusterSnapshotRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CopyDbClusterSnapshotErrorBody]:
        """Copies a snapshot of a DB cluster. To copy a DB cluster snapshot from a shared manual DB cluster snapshot,
        SourceDBClusterSnapshotIdentifier must be the Amazon Resource Name (ARN) of the shared DB cluster snapshot.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CopyDBClusterSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCopyDbClusterSnapshotRequest | ActionCopyDbClusterSnapshotRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=copy_db_cluster_snapshot_error_mapper,
            request_options=request_options,
        )

    def copy_db_parameter_group(
        self,
        body: ActionCopyDbParameterGroupRequest | ActionCopyDbParameterGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CopyDbParameterGroupErrorBody]:
        """Copies the specified DB parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CopyDBParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCopyDbParameterGroupRequest | ActionCopyDbParameterGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=copy_db_parameter_group_error_mapper,
            request_options=request_options,
        )

    def delete_db_subnet_group(
        self,
        body: ActionDeleteDbSubnetGroupRequest | ActionDeleteDbSubnetGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDbSubnetGroupErrorBody]:
        """Deletes a DB subnet group. The specified database subnet group must not be associated with any DB instances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteDBSubnetGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteDbSubnetGroupRequest | ActionDeleteDbSubnetGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_db_subnet_group_error_mapper,
            request_options=request_options,
        )

    def delete_propertygraph_statistics(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeletePropertygraphStatisticsOutput, DeletePropertygraphStatisticsErrorBody]:
        """Deletes statistics for Gremlin and openCypher (property graph) data. When invoking this operation in a
        Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy
        attached that allows the neptune-db:DeleteStatistics IAM action in that cluster.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_neptune_open_cypher_api("/propertygraph/statistics"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeletePropertygraphStatisticsOutput],
            error_mapper=delete_propertygraph_statistics_error_mapper,
            request_options=request_options,
        )

    def describe_db_cluster_parameters(
        self,
        body: ActionDescribeDbClusterParametersRequest | ActionDescribeDbClusterParametersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDbClusterParametersErrorBody]:
        """Returns the detailed parameter list for a particular DB cluster parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBClusterParameters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeDbClusterParametersRequest | ActionDescribeDbClusterParametersRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_db_cluster_parameters_error_mapper,
            request_options=request_options,
        )

    def describe_db_cluster_snapshot_attributes(
        self,
        body: ActionDescribeDbClusterSnapshotAttributesRequest | ActionDescribeDbClusterSnapshotAttributesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDbClusterSnapshotAttributesErrorBody]:
        """Returns a list of DB cluster snapshot attribute names and values for a manual DB cluster snapshot. When
        sharing snapshots with other Amazon accounts, DescribeDBClusterSnapshotAttributes returns the restore attribute
        and a list of IDs for the Amazon accounts that are authorized to copy or restore the manual DB cluster snapshot.
        If all is included in the list of values for the restore attribute, then the manual DB cluster snapshot is
        public and can be copied or restored by all Amazon accounts. To add or remove access for an Amazon account to
        copy or restore a manual DB cluster snapshot, or to make the manual DB cluster snapshot public or private, use
        the ModifyDBClusterSnapshotAttribute API action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBClusterSnapshotAttributes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeDbClusterSnapshotAttributesRequest
                        | ActionDescribeDbClusterSnapshotAttributesRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_db_cluster_snapshot_attributes_error_mapper,
            request_options=request_options,
        )

    def describe_db_parameters(
        self,
        body: ActionDescribeDbParametersRequest | ActionDescribeDbParametersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDbParametersErrorBody]:
        """Returns the detailed parameter list for a particular DB parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBParameters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeDbParametersRequest | ActionDescribeDbParametersRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_db_parameters_error_mapper,
            request_options=request_options,
        )

    def describe_engine_default_cluster_parameters(
        self,
        body: (
            ActionDescribeEngineDefaultClusterParametersRequest
            | ActionDescribeEngineDefaultClusterParametersRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns the default engine and system parameter information for the cluster database engine.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeEngineDefaultClusterParameters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeEngineDefaultClusterParametersRequest
                        | ActionDescribeEngineDefaultClusterParametersRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_engine_default_parameters(
        self,
        body: ActionDescribeEngineDefaultParametersRequest | ActionDescribeEngineDefaultParametersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns the default engine and system parameter information for the specified database engine.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeEngineDefaultParameters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeEngineDefaultParametersRequest | ActionDescribeEngineDefaultParametersRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_event_categories(
        self,
        body: ActionDescribeEventCategoriesRequest | ActionDescribeEventCategoriesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Displays a list of categories for all event source types, or, if specified, for a specified source type.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeEventCategories"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeEventCategoriesRequest | ActionDescribeEventCategoriesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_orderable_db_instance_options(
        self,
        body: ActionDescribeOrderableDbInstanceOptionsRequest | ActionDescribeOrderableDbInstanceOptionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns a list of orderable DB instance options for the specified engine.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeOrderableDBInstanceOptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeOrderableDbInstanceOptionsRequest
                        | ActionDescribeOrderableDbInstanceOptionsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_valid_db_instance_modifications(
        self,
        body: ActionDescribeValidDbInstanceModificationsRequest | ActionDescribeValidDbInstanceModificationsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeValidDbInstanceModificationsErrorBody]:
        """You can call DescribeValidDBInstanceModifications to learn what modifications you can make to your DB
        instance. You can use this information when you call ModifyDBInstance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeValidDBInstanceModifications"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeValidDbInstanceModificationsRequest
                        | ActionDescribeValidDbInstanceModificationsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_valid_db_instance_modifications_error_mapper,
            request_options=request_options,
        )

    def execute_fast_reset(
        self,
        *,
        body: SystemRequest | SystemRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ExecuteFastResetOutput, ExecuteFastResetErrorBody]:
        """The fast reset REST API lets you reset a Neptune graph quicky and easily, removing all of its data. Neptune
        fast reset is a two-step process. First you call ExecuteFastReset with action set to initiateDatabaseReset. This
        returns a UUID token which you then include when calling ExecuteFastReset again with action set to
        performDatabaseReset. See Empty an Amazon Neptune DB cluster using the fast reset API. When invoking this
        operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must
        have a policy attached that allows the neptune-db:ResetDatabase IAM action in that cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_neptune_open_cypher_api("/system"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SystemRequest | SystemRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ExecuteFastResetOutput],
            error_mapper=execute_fast_reset_error_mapper,
            request_options=request_options,
        )

    def failover_db_cluster(
        self,
        body: ActionFailoverDbClusterRequest | ActionFailoverDbClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, FailoverDbClusterErrorBody]:
        """Forces a failover for a DB cluster. A failover for a DB cluster promotes one of the Read Replicas (read-only
        instances) in the DB cluster to be the primary instance (the cluster writer). Amazon Neptune will automatically
        fail over to a Read Replica, if one exists, when the primary instance fails. You can force a failover when you
        want to simulate a failure of a primary instance for testing. Because each instance in a DB cluster has its own
        endpoint address, you will need to clean up and re-establish any existing connections that use those endpoint
        addresses when the failover is complete.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=FailoverDBCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionFailoverDbClusterRequest | ActionFailoverDbClusterRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=failover_db_cluster_error_mapper,
            request_options=request_options,
        )

    def failover_global_cluster(
        self,
        body: ActionFailoverGlobalClusterRequest | ActionFailoverGlobalClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, FailoverGlobalClusterErrorBody]:
        """Initiates the failover process for a Neptune global database. A failover for a Neptune global database
        promotes one of secondary read-only DB clusters to be the primary DB cluster and demotes the primary DB cluster
        to being a secondary (read-only) DB cluster. In other words, the role of the current primary DB cluster and the
        selected target secondary DB cluster are switched. The selected secondary DB cluster assumes full read/write
        capabilities for the Neptune global database. This action applies only to Neptune global databases. This action
        is only intended for use on healthy Neptune global databases with healthy Neptune DB clusters and no region-wide
        outages, to test disaster recovery scenarios or to reconfigure the global database topology.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=FailoverGlobalCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionFailoverGlobalClusterRequest | ActionFailoverGlobalClusterRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=failover_global_cluster_error_mapper,
            request_options=request_options,
        )

    def get_graph_summary(
        self,
        graph_identifier: str,
        *,
        mode: ModeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetGraphSummaryOutput, GetGraphSummaryErrorBody]:
        """Gets a graph summary for a property graph.

        Args:
            graph_identifier: The unique identifier of the Neptune Analytics graph.
            mode: The summary mode can take one of two values: basic (the default), and detailed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/summary"),
            query_params=[param[ModeOrStr | None]("mode", mode)],
            headers=[param[str]("graphIdentifier", graph_identifier)],
            auth_scheme=self._auth.sigv4_neptune_graph,
            decoder=json_decoder[GetGraphSummaryOutput],
            error_mapper=get_graph_summary_error_mapper,
            request_options=request_options,
        )

    def get_propertygraph_summary(
        self, *, mode: ModeVariantVcfqqeOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetPropertygraphSummaryOutput, GetPropertygraphSummaryErrorBody]:
        """Gets a graph summary for a property graph. When invoking this operation in a Neptune cluster that has IAM
        authentication enabled, the IAM user or role making the request must have a policy attached that allows the
        neptune-db:GetGraphSummary IAM action in that cluster.

        Args:
            mode: Mode can take one of two values: BASIC (the default), and DETAILED.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_neptune_open_cypher_api("/propertygraph/statistics/summary"),
            query_params=[param[ModeVariantVcfqqeOrStr | None]("mode", mode)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetPropertygraphSummaryOutput],
            error_mapper=get_propertygraph_summary_error_mapper,
            request_options=request_options,
        )

    def get_rdf_graph_summary(
        self, *, mode: ModeVariantVcfqqeOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetRdfGraphSummaryOutput, GetRdfGraphSummaryErrorBody]:
        """Gets a graph summary for an RDF graph. When invoking this operation in a Neptune cluster that has IAM
        authentication enabled, the IAM user or role making the request must have a policy attached that allows the
        neptune-db:GetGraphSummary IAM action in that cluster.

        Args:
            mode: Mode can take one of two values: BASIC (the default), and DETAILED.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_neptune_open_cypher_api("/rdf/statistics/summary"),
            query_params=[param[ModeVariantVcfqqeOrStr | None]("mode", mode)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRdfGraphSummaryOutput],
            error_mapper=get_rdf_graph_summary_error_mapper,
            request_options=request_options,
        )

    def modify_db_cluster_snapshot_attribute(
        self,
        body: ActionModifyDbClusterSnapshotAttributeRequest | ActionModifyDbClusterSnapshotAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyDbClusterSnapshotAttributeErrorBody]:
        """Adds an attribute and values to, or removes an attribute and values from, a manual DB cluster snapshot. To
        share a manual DB cluster snapshot with other Amazon accounts, specify restore as the AttributeName and use the
        ValuesToAdd parameter to add a list of IDs of the Amazon accounts that are authorized to restore the manual DB
        cluster snapshot. Use the value all to make the manual DB cluster snapshot public, which means that it can be
        copied or restored by all Amazon accounts. Do not add the all value for any manual DB cluster snapshots that
        contain private information that you don't want available to all Amazon accounts. If a manual DB cluster
        snapshot is encrypted, it can be shared, but only by specifying a list of authorized Amazon account IDs for the
        ValuesToAdd parameter. You can't use all as a value for that parameter in this case. To view which Amazon
        accounts have access to copy or restore a manual DB cluster snapshot, or whether a manual DB cluster snapshot
        public or private, use the DescribeDBClusterSnapshotAttributes API action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyDBClusterSnapshotAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionModifyDbClusterSnapshotAttributeRequest | ActionModifyDbClusterSnapshotAttributeRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_db_cluster_snapshot_attribute_error_mapper,
            request_options=request_options,
        )

    def modify_db_subnet_group(
        self,
        body: ActionModifyDbSubnetGroupRequest | ActionModifyDbSubnetGroupRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyDbSubnetGroupErrorBody]:
        """Modifies an existing DB subnet group. DB subnet groups must contain at least one subnet in at least two AZs
        in the Amazon Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyDBSubnetGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyDbSubnetGroupRequest | ActionModifyDbSubnetGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=modify_db_subnet_group_error_mapper,
            request_options=request_options,
        )

    def promote_read_replica_db_cluster(
        self,
        body: ActionPromoteReadReplicaDbClusterRequest | ActionPromoteReadReplicaDbClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PromoteReadReplicaDbClusterErrorBody]:
        """Not supported.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PromoteReadReplicaDBCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionPromoteReadReplicaDbClusterRequest | ActionPromoteReadReplicaDbClusterRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=promote_read_replica_db_cluster_error_mapper,
            request_options=request_options,
        )

    def reboot_db_instance(
        self,
        body: ActionRebootDbInstanceRequest | ActionRebootDbInstanceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RebootDbInstanceErrorBody]:
        """You might need to reboot your DB instance, usually for maintenance reasons. For example, if you make certain
        modifications, or if you change the DB parameter group associated with the DB instance, you must reboot the
        instance for the changes to take effect. Rebooting a DB instance restarts the database engine service. Rebooting
        a DB instance results in a momentary outage, during which the DB instance status is set to rebooting.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RebootDBInstance"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionRebootDbInstanceRequest | ActionRebootDbInstanceRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=reboot_db_instance_error_mapper,
            request_options=request_options,
        )

    def remove_from_global_cluster(
        self,
        body: ActionRemoveFromGlobalClusterRequest | ActionRemoveFromGlobalClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveFromGlobalClusterErrorBody]:
        """Detaches a Neptune DB cluster from a Neptune global database. A secondary cluster becomes a normal standalone
        cluster with read-write capability instead of being read-only, and no longer receives data from the primary
        cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RemoveFromGlobalCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRemoveFromGlobalClusterRequest | ActionRemoveFromGlobalClusterRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=remove_from_global_cluster_error_mapper,
            request_options=request_options,
        )

    def remove_source_identifier_from_subscription(
        self,
        body: (
            ActionRemoveSourceIdentifierFromSubscriptionRequest
            | ActionRemoveSourceIdentifierFromSubscriptionRequestDict
        ),
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveSourceIdentifierFromSubscriptionErrorBody]:
        """Removes a source identifier from an existing event notification subscription.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RemoveSourceIdentifierFromSubscription"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionRemoveSourceIdentifierFromSubscriptionRequest
                        | ActionRemoveSourceIdentifierFromSubscriptionRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=remove_source_identifier_from_subscription_error_mapper,
            request_options=request_options,
        )

    def remove_tags_from_resource(
        self,
        body: ActionRemoveTagsFromResourceRequest | ActionRemoveTagsFromResourceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveTagsFromResourceErrorBody]:
        """Removes metadata tags from an Amazon Neptune resource.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RemoveTagsFromResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRemoveTagsFromResourceRequest | ActionRemoveTagsFromResourceRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=remove_tags_from_resource_error_mapper,
            request_options=request_options,
        )

    def start_graph(
        self, graph_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[StartGraphOutput, StartGraphErrorBody]:
        """Starts the specific graph.

        Args:
            graph_identifier: The unique identifier of the Neptune Analytics graph.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/graphs/{graphIdentifier}/start"),
            path_params=[param[str]("graphIdentifier", graph_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4_neptune_graph,
            decoder=json_decoder[StartGraphOutput],
            error_mapper=start_graph_error_mapper,
            request_options=request_options,
        )

    def stop_graph(
        self, graph_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[StopGraphOutput, StopGraphErrorBody]:
        """Stops the specific graph.

        Args:
            graph_identifier: The unique identifier of the Neptune Analytics graph.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/graphs/{graphIdentifier}/stop"),
            path_params=[param[str]("graphIdentifier", graph_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4_neptune_graph,
            decoder=json_decoder[StopGraphOutput],
            error_mapper=stop_graph_error_mapper,
            request_options=request_options,
        )

    def switchover_global_cluster(
        self,
        body: ActionSwitchoverGlobalClusterRequest | ActionSwitchoverGlobalClusterRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SwitchoverGlobalClusterErrorBody]:
        """Switches over the specified secondary DB cluster to be the new primary DB cluster in the global database
        cluster. Switchover operations were previously called "managed planned failovers." Promotes the specified
        secondary cluster to assume full read/write capabilities and demotes the current primary cluster to a secondary
        (read-only) cluster, maintaining the original replication topology. All secondary clusters are synchronized with
        the primary at the beginning of the process so the new primary continues operations for the global database
        without losing any data. Your database is unavailable for a short time while the primary and selected secondary
        clusters are assuming their new roles. This operation is intended for controlled environments, for operations
        such as "regional rotation" or to fall back to the original primary after a global database failover.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SwitchoverGlobalCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionSwitchoverGlobalClusterRequest | ActionSwitchoverGlobalClusterRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=switchover_global_cluster_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResourceErrorBody]:
        """Adds tags to the specified resource.

        Args:
            resource_arn: ARN of the resource for which tags need to be added.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequest | TagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4_neptune_graph,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], UntagResourceErrorBody]:
        """Removes the specified tags from the specified resource.

        Args:
            resource_arn: ARN of the resource whose tag needs to be removed.
            tag_keys: Tag keys for the tags to be removed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4_neptune_graph,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_source_identifier_to_subscription(
        self,
        body: ActionAddSourceIdentifierToSubscriptionRequest | ActionAddSourceIdentifierToSubscriptionRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddSourceIdentifierToSubscriptionErrorBody]:
        """Adds a source identifier to an existing event notification subscription.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AddSourceIdentifierToSubscription"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionAddSourceIdentifierToSubscriptionRequest | ActionAddSourceIdentifierToSubscriptionRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=add_source_identifier_to_subscription_error_mapper,
            request_options=request_options,
        )

    async def cancel_index_rebuild(
        self, rebuild_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CancelIndexRebuildOutput, CancelIndexRebuildErrorBody]:
        """Cancels an in-progress index rebuild operation. When invoking this operation in a Neptune cluster that has
        IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the
        neptune-db:CancelIndexRebuild IAM action in that cluster.

        Args:
            rebuild_id: The unique identifier of the index rebuild job to cancel.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_neptune_open_cypher_api(
                "/storage/indexes/rebuilds/{rebuildId}/cancel"
            ),
            path_params=[param[str]("rebuildId", rebuild_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CancelIndexRebuildOutput],
            error_mapper=cancel_index_rebuild_error_mapper,
            request_options=request_options,
        )

    async def copy_db_cluster_parameter_group(
        self,
        body: ActionCopyDbClusterParameterGroupRequest | ActionCopyDbClusterParameterGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CopyDbClusterParameterGroupErrorBody]:
        """Copies the specified DB cluster parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CopyDBClusterParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCopyDbClusterParameterGroupRequest | ActionCopyDbClusterParameterGroupRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=copy_db_cluster_parameter_group_error_mapper,
            request_options=request_options,
        )

    async def copy_db_cluster_snapshot(
        self,
        body: ActionCopyDbClusterSnapshotRequest | ActionCopyDbClusterSnapshotRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CopyDbClusterSnapshotErrorBody]:
        """Copies a snapshot of a DB cluster. To copy a DB cluster snapshot from a shared manual DB cluster snapshot,
        SourceDBClusterSnapshotIdentifier must be the Amazon Resource Name (ARN) of the shared DB cluster snapshot.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CopyDBClusterSnapshot"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCopyDbClusterSnapshotRequest | ActionCopyDbClusterSnapshotRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=copy_db_cluster_snapshot_error_mapper,
            request_options=request_options,
        )

    async def copy_db_parameter_group(
        self,
        body: ActionCopyDbParameterGroupRequest | ActionCopyDbParameterGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CopyDbParameterGroupErrorBody]:
        """Copies the specified DB parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CopyDBParameterGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCopyDbParameterGroupRequest | ActionCopyDbParameterGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=copy_db_parameter_group_error_mapper,
            request_options=request_options,
        )

    async def delete_db_subnet_group(
        self,
        body: ActionDeleteDbSubnetGroupRequest | ActionDeleteDbSubnetGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteDbSubnetGroupErrorBody]:
        """Deletes a DB subnet group. The specified database subnet group must not be associated with any DB instances.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteDBSubnetGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteDbSubnetGroupRequest | ActionDeleteDbSubnetGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_db_subnet_group_error_mapper,
            request_options=request_options,
        )

    async def delete_propertygraph_statistics(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DeletePropertygraphStatisticsOutput, DeletePropertygraphStatisticsErrorBody]:
        """Deletes statistics for Gremlin and openCypher (property graph) data. When invoking this operation in a
        Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy
        attached that allows the neptune-db:DeleteStatistics IAM action in that cluster.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_neptune_open_cypher_api("/propertygraph/statistics"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeletePropertygraphStatisticsOutput],
            error_mapper=delete_propertygraph_statistics_error_mapper,
            request_options=request_options,
        )

    async def describe_db_cluster_parameters(
        self,
        body: ActionDescribeDbClusterParametersRequest | ActionDescribeDbClusterParametersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDbClusterParametersErrorBody]:
        """Returns the detailed parameter list for a particular DB cluster parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBClusterParameters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeDbClusterParametersRequest | ActionDescribeDbClusterParametersRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_db_cluster_parameters_error_mapper,
            request_options=request_options,
        )

    async def describe_db_cluster_snapshot_attributes(
        self,
        body: ActionDescribeDbClusterSnapshotAttributesRequest | ActionDescribeDbClusterSnapshotAttributesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDbClusterSnapshotAttributesErrorBody]:
        """Returns a list of DB cluster snapshot attribute names and values for a manual DB cluster snapshot. When
        sharing snapshots with other Amazon accounts, DescribeDBClusterSnapshotAttributes returns the restore attribute
        and a list of IDs for the Amazon accounts that are authorized to copy or restore the manual DB cluster snapshot.
        If all is included in the list of values for the restore attribute, then the manual DB cluster snapshot is
        public and can be copied or restored by all Amazon accounts. To add or remove access for an Amazon account to
        copy or restore a manual DB cluster snapshot, or to make the manual DB cluster snapshot public or private, use
        the ModifyDBClusterSnapshotAttribute API action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBClusterSnapshotAttributes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeDbClusterSnapshotAttributesRequest
                        | ActionDescribeDbClusterSnapshotAttributesRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_db_cluster_snapshot_attributes_error_mapper,
            request_options=request_options,
        )

    async def describe_db_parameters(
        self,
        body: ActionDescribeDbParametersRequest | ActionDescribeDbParametersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeDbParametersErrorBody]:
        """Returns the detailed parameter list for a particular DB parameter group.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDBParameters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeDbParametersRequest | ActionDescribeDbParametersRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_db_parameters_error_mapper,
            request_options=request_options,
        )

    async def describe_engine_default_cluster_parameters(
        self,
        body: (
            ActionDescribeEngineDefaultClusterParametersRequest
            | ActionDescribeEngineDefaultClusterParametersRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns the default engine and system parameter information for the cluster database engine.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeEngineDefaultClusterParameters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeEngineDefaultClusterParametersRequest
                        | ActionDescribeEngineDefaultClusterParametersRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_engine_default_parameters(
        self,
        body: ActionDescribeEngineDefaultParametersRequest | ActionDescribeEngineDefaultParametersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns the default engine and system parameter information for the specified database engine.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeEngineDefaultParameters"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeEngineDefaultParametersRequest | ActionDescribeEngineDefaultParametersRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_event_categories(
        self,
        body: ActionDescribeEventCategoriesRequest | ActionDescribeEventCategoriesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Displays a list of categories for all event source types, or, if specified, for a specified source type.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeEventCategories"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeEventCategoriesRequest | ActionDescribeEventCategoriesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_orderable_db_instance_options(
        self,
        body: ActionDescribeOrderableDbInstanceOptionsRequest | ActionDescribeOrderableDbInstanceOptionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Returns a list of orderable DB instance options for the specified engine.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeOrderableDBInstanceOptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeOrderableDbInstanceOptionsRequest
                        | ActionDescribeOrderableDbInstanceOptionsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_valid_db_instance_modifications(
        self,
        body: ActionDescribeValidDbInstanceModificationsRequest | ActionDescribeValidDbInstanceModificationsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeValidDbInstanceModificationsErrorBody]:
        """You can call DescribeValidDBInstanceModifications to learn what modifications you can make to your DB
        instance. You can use this information when you call ModifyDBInstance.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeValidDBInstanceModifications"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionDescribeValidDbInstanceModificationsRequest
                        | ActionDescribeValidDbInstanceModificationsRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_valid_db_instance_modifications_error_mapper,
            request_options=request_options,
        )

    async def execute_fast_reset(
        self,
        *,
        body: SystemRequest | SystemRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ExecuteFastResetOutput, ExecuteFastResetErrorBody]:
        """The fast reset REST API lets you reset a Neptune graph quicky and easily, removing all of its data. Neptune
        fast reset is a two-step process. First you call ExecuteFastReset with action set to initiateDatabaseReset. This
        returns a UUID token which you then include when calling ExecuteFastReset again with action set to
        performDatabaseReset. See Empty an Amazon Neptune DB cluster using the fast reset API. When invoking this
        operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must
        have a policy attached that allows the neptune-db:ResetDatabase IAM action in that cluster.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_neptune_open_cypher_api("/system"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[SystemRequest | SystemRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ExecuteFastResetOutput],
            error_mapper=execute_fast_reset_error_mapper,
            request_options=request_options,
        )

    async def failover_db_cluster(
        self,
        body: ActionFailoverDbClusterRequest | ActionFailoverDbClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, FailoverDbClusterErrorBody]:
        """Forces a failover for a DB cluster. A failover for a DB cluster promotes one of the Read Replicas (read-only
        instances) in the DB cluster to be the primary instance (the cluster writer). Amazon Neptune will automatically
        fail over to a Read Replica, if one exists, when the primary instance fails. You can force a failover when you
        want to simulate a failure of a primary instance for testing. Because each instance in a DB cluster has its own
        endpoint address, you will need to clean up and re-establish any existing connections that use those endpoint
        addresses when the failover is complete.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=FailoverDBCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionFailoverDbClusterRequest | ActionFailoverDbClusterRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=failover_db_cluster_error_mapper,
            request_options=request_options,
        )

    async def failover_global_cluster(
        self,
        body: ActionFailoverGlobalClusterRequest | ActionFailoverGlobalClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, FailoverGlobalClusterErrorBody]:
        """Initiates the failover process for a Neptune global database. A failover for a Neptune global database
        promotes one of secondary read-only DB clusters to be the primary DB cluster and demotes the primary DB cluster
        to being a secondary (read-only) DB cluster. In other words, the role of the current primary DB cluster and the
        selected target secondary DB cluster are switched. The selected secondary DB cluster assumes full read/write
        capabilities for the Neptune global database. This action applies only to Neptune global databases. This action
        is only intended for use on healthy Neptune global databases with healthy Neptune DB clusters and no region-wide
        outages, to test disaster recovery scenarios or to reconfigure the global database topology.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=FailoverGlobalCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionFailoverGlobalClusterRequest | ActionFailoverGlobalClusterRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=failover_global_cluster_error_mapper,
            request_options=request_options,
        )

    async def get_graph_summary(
        self,
        graph_identifier: str,
        *,
        mode: ModeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetGraphSummaryOutput, GetGraphSummaryErrorBody]:
        """Gets a graph summary for a property graph.

        Args:
            graph_identifier: The unique identifier of the Neptune Analytics graph.
            mode: The summary mode can take one of two values: basic (the default), and detailed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary("/summary"),
            query_params=[param[ModeOrStr | None]("mode", mode)],
            headers=[param[str]("graphIdentifier", graph_identifier)],
            auth_scheme=self._auth.sigv4_neptune_graph,
            decoder=async_json_decoder[GetGraphSummaryOutput],
            error_mapper=get_graph_summary_error_mapper,
            request_options=request_options,
        )

    async def get_propertygraph_summary(
        self, *, mode: ModeVariantVcfqqeOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetPropertygraphSummaryOutput, GetPropertygraphSummaryErrorBody]:
        """Gets a graph summary for a property graph. When invoking this operation in a Neptune cluster that has IAM
        authentication enabled, the IAM user or role making the request must have a policy attached that allows the
        neptune-db:GetGraphSummary IAM action in that cluster.

        Args:
            mode: Mode can take one of two values: BASIC (the default), and DETAILED.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_neptune_open_cypher_api("/propertygraph/statistics/summary"),
            query_params=[param[ModeVariantVcfqqeOrStr | None]("mode", mode)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetPropertygraphSummaryOutput],
            error_mapper=get_propertygraph_summary_error_mapper,
            request_options=request_options,
        )

    async def get_rdf_graph_summary(
        self, *, mode: ModeVariantVcfqqeOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetRdfGraphSummaryOutput, GetRdfGraphSummaryErrorBody]:
        """Gets a graph summary for an RDF graph. When invoking this operation in a Neptune cluster that has IAM
        authentication enabled, the IAM user or role making the request must have a policy attached that allows the
        neptune-db:GetGraphSummary IAM action in that cluster.

        Args:
            mode: Mode can take one of two values: BASIC (the default), and DETAILED.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_neptune_open_cypher_api("/rdf/statistics/summary"),
            query_params=[param[ModeVariantVcfqqeOrStr | None]("mode", mode)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRdfGraphSummaryOutput],
            error_mapper=get_rdf_graph_summary_error_mapper,
            request_options=request_options,
        )

    async def modify_db_cluster_snapshot_attribute(
        self,
        body: ActionModifyDbClusterSnapshotAttributeRequest | ActionModifyDbClusterSnapshotAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyDbClusterSnapshotAttributeErrorBody]:
        """Adds an attribute and values to, or removes an attribute and values from, a manual DB cluster snapshot. To
        share a manual DB cluster snapshot with other Amazon accounts, specify restore as the AttributeName and use the
        ValuesToAdd parameter to add a list of IDs of the Amazon accounts that are authorized to restore the manual DB
        cluster snapshot. Use the value all to make the manual DB cluster snapshot public, which means that it can be
        copied or restored by all Amazon accounts. Do not add the all value for any manual DB cluster snapshots that
        contain private information that you don't want available to all Amazon accounts. If a manual DB cluster
        snapshot is encrypted, it can be shared, but only by specifying a list of authorized Amazon account IDs for the
        ValuesToAdd parameter. You can't use all as a value for that parameter in this case. To view which Amazon
        accounts have access to copy or restore a manual DB cluster snapshot, or whether a manual DB cluster snapshot
        public or private, use the DescribeDBClusterSnapshotAttributes API action.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyDBClusterSnapshotAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionModifyDbClusterSnapshotAttributeRequest | ActionModifyDbClusterSnapshotAttributeRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_db_cluster_snapshot_attribute_error_mapper,
            request_options=request_options,
        )

    async def modify_db_subnet_group(
        self,
        body: ActionModifyDbSubnetGroupRequest | ActionModifyDbSubnetGroupRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ModifyDbSubnetGroupErrorBody]:
        """Modifies an existing DB subnet group. DB subnet groups must contain at least one subnet in at least two AZs
        in the Amazon Region.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyDBSubnetGroup"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyDbSubnetGroupRequest | ActionModifyDbSubnetGroupRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=modify_db_subnet_group_error_mapper,
            request_options=request_options,
        )

    async def promote_read_replica_db_cluster(
        self,
        body: ActionPromoteReadReplicaDbClusterRequest | ActionPromoteReadReplicaDbClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PromoteReadReplicaDbClusterErrorBody]:
        """Not supported.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=PromoteReadReplicaDBCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionPromoteReadReplicaDbClusterRequest | ActionPromoteReadReplicaDbClusterRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=promote_read_replica_db_cluster_error_mapper,
            request_options=request_options,
        )

    async def reboot_db_instance(
        self,
        body: ActionRebootDbInstanceRequest | ActionRebootDbInstanceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RebootDbInstanceErrorBody]:
        """You might need to reboot your DB instance, usually for maintenance reasons. For example, if you make certain
        modifications, or if you change the DB parameter group associated with the DB instance, you must reboot the
        instance for the changes to take effect. Rebooting a DB instance restarts the database engine service. Rebooting
        a DB instance results in a momentary outage, during which the DB instance status is set to rebooting.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RebootDBInstance"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionRebootDbInstanceRequest | ActionRebootDbInstanceRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=reboot_db_instance_error_mapper,
            request_options=request_options,
        )

    async def remove_from_global_cluster(
        self,
        body: ActionRemoveFromGlobalClusterRequest | ActionRemoveFromGlobalClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveFromGlobalClusterErrorBody]:
        """Detaches a Neptune DB cluster from a Neptune global database. A secondary cluster becomes a normal standalone
        cluster with read-write capability instead of being read-only, and no longer receives data from the primary
        cluster.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RemoveFromGlobalCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRemoveFromGlobalClusterRequest | ActionRemoveFromGlobalClusterRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=remove_from_global_cluster_error_mapper,
            request_options=request_options,
        )

    async def remove_source_identifier_from_subscription(
        self,
        body: (
            ActionRemoveSourceIdentifierFromSubscriptionRequest
            | ActionRemoveSourceIdentifierFromSubscriptionRequestDict
        ),
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveSourceIdentifierFromSubscriptionErrorBody]:
        """Removes a source identifier from an existing event notification subscription.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RemoveSourceIdentifierFromSubscription"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        ActionRemoveSourceIdentifierFromSubscriptionRequest
                        | ActionRemoveSourceIdentifierFromSubscriptionRequestDict
                    )
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=remove_source_identifier_from_subscription_error_mapper,
            request_options=request_options,
        )

    async def remove_tags_from_resource(
        self,
        body: ActionRemoveTagsFromResourceRequest | ActionRemoveTagsFromResourceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RemoveTagsFromResourceErrorBody]:
        """Removes metadata tags from an Amazon Neptune resource.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=RemoveTagsFromResource"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionRemoveTagsFromResourceRequest | ActionRemoveTagsFromResourceRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=remove_tags_from_resource_error_mapper,
            request_options=request_options,
        )

    async def start_graph(
        self, graph_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[StartGraphOutput, StartGraphErrorBody]:
        """Starts the specific graph.

        Args:
            graph_identifier: The unique identifier of the Neptune Analytics graph.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/graphs/{graphIdentifier}/start"),
            path_params=[param[str]("graphIdentifier", graph_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4_neptune_graph,
            decoder=async_json_decoder[StartGraphOutput],
            error_mapper=start_graph_error_mapper,
            request_options=request_options,
        )

    async def stop_graph(
        self, graph_identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[StopGraphOutput, StopGraphErrorBody]:
        """Stops the specific graph.

        Args:
            graph_identifier: The unique identifier of the Neptune Analytics graph.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/graphs/{graphIdentifier}/stop"),
            path_params=[param[str]("graphIdentifier", graph_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4_neptune_graph,
            decoder=async_json_decoder[StopGraphOutput],
            error_mapper=stop_graph_error_mapper,
            request_options=request_options,
        )

    async def switchover_global_cluster(
        self,
        body: ActionSwitchoverGlobalClusterRequest | ActionSwitchoverGlobalClusterRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SwitchoverGlobalClusterErrorBody]:
        """Switches over the specified secondary DB cluster to be the new primary DB cluster in the global database
        cluster. Switchover operations were previously called "managed planned failovers." Promotes the specified
        secondary cluster to assume full read/write capabilities and demotes the current primary cluster to a secondary
        (read-only) cluster, maintaining the original replication topology. All secondary clusters are synchronized with
        the primary at the beginning of the process so the new primary continues operations for the global database
        without losing any data. Your database is unavailable for a short time while the primary and selected secondary
        clusters are assuming their new roles. This operation is intended for controlled environments, for operations
        such as "regional rotation" or to fall back to the original primary after a global database failover.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=SwitchoverGlobalCluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionSwitchoverGlobalClusterRequest | ActionSwitchoverGlobalClusterRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=switchover_global_cluster_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TagResourceErrorBody]:
        """Adds tags to the specified resource.

        Args:
            resource_arn: ARN of the resource for which tags need to be added.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequest | TagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4_neptune_graph,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], UntagResourceErrorBody]:
        """Removes the specified tags from the specified resource.

        Args:
            resource_arn: ARN of the resource whose tag needs to be removed.
            tag_keys: Tag keys for the tags to be removed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.secondary("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4_neptune_graph,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )
