<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_neptune/apis/operations.py` · 33 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.add_source_identifier_to_subscription

- **Route**: `POST /?Action=AddSourceIdentifierToSubscription`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def add_source_identifier_to_subscription(body: ActionAddSourceIdentifierToSubscriptionRequest | ActionAddSourceIdentifierToSubscriptionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AddSourceIdentifierToSubscriptionErrorBody]`
- **Error**: `AddSourceIdentifierToSubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionAddSourceIdentifierToSubscriptionRequest` | `amazon_neptune/models/action_add_source_identifier_to_subscription_request.py` |
| `ActionAddSourceIdentifierToSubscriptionRequestDict` | `amazon_neptune/models/action_add_source_identifier_to_subscription_request.py` |
| `AddSourceIdentifierToSubscriptionErrorBody` | `amazon_neptune/errors/add_source_identifier_to_subscription_error.py` |

### client.operations.cancel_index_rebuild

- **Route**: `POST /storage/indexes/rebuilds/{rebuildId}/cancel`
- **Auth**: `sigv4`
- **Server**: `default_amazon_neptune_open_cypher_api`
- **Signature**: `def cancel_index_rebuild(rebuild_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rebuild_id`
- **Params**: `rebuild_id` — path `rebuildId`
- **Returns (parsed)**: `CancelIndexRebuildOutput`
- **Returns (raw)**: `ApiResult[CancelIndexRebuildOutput, CancelIndexRebuildErrorBody]`
- **Error**: `CancelIndexRebuildErrorBody` — **Case A (typed)**
- **Error arms**: `ConstraintViolationException` [400] · `NeptuneDbAccessDeniedException` [403] · `MethodNotAllowedException` [405] · `ClientTimeoutException` [408] · `TooManyRequestsException` [429] · `CancelledByMaintenanceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CancelIndexRebuildOutput` | `amazon_neptune/models/cancel_index_rebuild_output.py` |
| `CancelIndexRebuildErrorBody` | `amazon_neptune/errors/cancel_index_rebuild_error.py` |
| `ConstraintViolationException` | `amazon_neptune/models/constraint_violation_exception.py` |
| `NeptuneDbAccessDeniedException` | `amazon_neptune/models/neptune_db_access_denied_exception.py` |
| `MethodNotAllowedException` | `amazon_neptune/models/method_not_allowed_exception.py` |
| `ClientTimeoutException` | `amazon_neptune/models/client_timeout_exception.py` |
| `TooManyRequestsException` | `amazon_neptune/models/too_many_requests_exception.py` |
| `CancelledByMaintenanceException` | `amazon_neptune/models/cancelled_by_maintenance_exception.py` |

### client.operations.copy_db_cluster_parameter_group

- **Route**: `POST /?Action=CopyDBClusterParameterGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def copy_db_cluster_parameter_group(body: ActionCopyDbClusterParameterGroupRequest | ActionCopyDbClusterParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CopyDbClusterParameterGroupErrorBody]`
- **Error**: `CopyDbClusterParameterGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCopyDbClusterParameterGroupRequest` | `amazon_neptune/models/action_copy_db_cluster_parameter_group_request.py` |
| `ActionCopyDbClusterParameterGroupRequestDict` | `amazon_neptune/models/action_copy_db_cluster_parameter_group_request.py` |
| `CopyDbClusterParameterGroupErrorBody` | `amazon_neptune/errors/copy_db_cluster_parameter_group_error.py` |

### client.operations.copy_db_cluster_snapshot

- **Route**: `POST /?Action=CopyDBClusterSnapshot`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def copy_db_cluster_snapshot(body: ActionCopyDbClusterSnapshotRequest | ActionCopyDbClusterSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CopyDbClusterSnapshotErrorBody]`
- **Error**: `CopyDbClusterSnapshotErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCopyDbClusterSnapshotRequest` | `amazon_neptune/models/action_copy_db_cluster_snapshot_request.py` |
| `ActionCopyDbClusterSnapshotRequestDict` | `amazon_neptune/models/action_copy_db_cluster_snapshot_request.py` |
| `CopyDbClusterSnapshotErrorBody` | `amazon_neptune/errors/copy_db_cluster_snapshot_error.py` |

### client.operations.copy_db_parameter_group

- **Route**: `POST /?Action=CopyDBParameterGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def copy_db_parameter_group(body: ActionCopyDbParameterGroupRequest | ActionCopyDbParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CopyDbParameterGroupErrorBody]`
- **Error**: `CopyDbParameterGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCopyDbParameterGroupRequest` | `amazon_neptune/models/action_copy_db_parameter_group_request.py` |
| `ActionCopyDbParameterGroupRequestDict` | `amazon_neptune/models/action_copy_db_parameter_group_request.py` |
| `CopyDbParameterGroupErrorBody` | `amazon_neptune/errors/copy_db_parameter_group_error.py` |

### client.operations.delete_db_subnet_group

- **Route**: `POST /?Action=DeleteDBSubnetGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_db_subnet_group(body: ActionDeleteDbSubnetGroupRequest | ActionDeleteDbSubnetGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDbSubnetGroupErrorBody]`
- **Error**: `DeleteDbSubnetGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteDbSubnetGroupRequest` | `amazon_neptune/models/action_delete_db_subnet_group_request.py` |
| `ActionDeleteDbSubnetGroupRequestDict` | `amazon_neptune/models/action_delete_db_subnet_group_request.py` |
| `DeleteDbSubnetGroupErrorBody` | `amazon_neptune/errors/delete_db_subnet_group_error.py` |

### client.operations.delete_propertygraph_statistics

- **Route**: `DELETE /propertygraph/statistics`
- **Auth**: `sigv4`
- **Server**: `default_amazon_neptune_open_cypher_api`
- **Signature**: `def delete_propertygraph_statistics(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `DeletePropertygraphStatisticsOutput`
- **Returns (raw)**: `ApiResult[DeletePropertygraphStatisticsOutput, DeletePropertygraphStatisticsErrorBody]`
- **Error**: `DeletePropertygraphStatisticsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `NeptuneDbAccessDeniedException` [403] · `ClientTimeoutException` [408] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePropertygraphStatisticsOutput` | `amazon_neptune/models/delete_propertygraph_statistics_output.py` |
| `DeletePropertygraphStatisticsErrorBody` | `amazon_neptune/errors/delete_propertygraph_statistics_error.py` |
| `BadRequestException` | `amazon_neptune/models/bad_request_exception.py` |
| `NeptuneDbAccessDeniedException` | `amazon_neptune/models/neptune_db_access_denied_exception.py` |
| `ClientTimeoutException` | `amazon_neptune/models/client_timeout_exception.py` |
| `TooManyRequestsException` | `amazon_neptune/models/too_many_requests_exception.py` |

### client.operations.describe_db_cluster_parameters

- **Route**: `POST /?Action=DescribeDBClusterParameters`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_db_cluster_parameters(body: ActionDescribeDbClusterParametersRequest | ActionDescribeDbClusterParametersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDbClusterParametersErrorBody]`
- **Error**: `DescribeDbClusterParametersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeDbClusterParametersRequest` | `amazon_neptune/models/action_describe_db_cluster_parameters_request.py` |
| `ActionDescribeDbClusterParametersRequestDict` | `amazon_neptune/models/action_describe_db_cluster_parameters_request.py` |
| `DescribeDbClusterParametersErrorBody` | `amazon_neptune/errors/describe_db_cluster_parameters_error.py` |

### client.operations.describe_db_cluster_snapshot_attributes

- **Route**: `POST /?Action=DescribeDBClusterSnapshotAttributes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_db_cluster_snapshot_attributes(body: ActionDescribeDbClusterSnapshotAttributesRequest | ActionDescribeDbClusterSnapshotAttributesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDbClusterSnapshotAttributesErrorBody]`
- **Error**: `DescribeDbClusterSnapshotAttributesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeDbClusterSnapshotAttributesRequest` | `amazon_neptune/models/action_describe_db_cluster_snapshot_attributes_request.py` |
| `ActionDescribeDbClusterSnapshotAttributesRequestDict` | `amazon_neptune/models/action_describe_db_cluster_snapshot_attributes_request.py` |
| `DescribeDbClusterSnapshotAttributesErrorBody` | `amazon_neptune/errors/describe_db_cluster_snapshot_attributes_error.py` |

### client.operations.describe_db_parameters

- **Route**: `POST /?Action=DescribeDBParameters`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_db_parameters(body: ActionDescribeDbParametersRequest | ActionDescribeDbParametersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDbParametersErrorBody]`
- **Error**: `DescribeDbParametersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeDbParametersRequest` | `amazon_neptune/models/action_describe_db_parameters_request.py` |
| `ActionDescribeDbParametersRequestDict` | `amazon_neptune/models/action_describe_db_parameters_request.py` |
| `DescribeDbParametersErrorBody` | `amazon_neptune/errors/describe_db_parameters_error.py` |

### client.operations.describe_engine_default_cluster_parameters

- **Route**: `POST /?Action=DescribeEngineDefaultClusterParameters`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_engine_default_cluster_parameters(body: ActionDescribeEngineDefaultClusterParametersRequest | ActionDescribeEngineDefaultClusterParametersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeEngineDefaultClusterParametersRequest` | `amazon_neptune/models/action_describe_engine_default_cluster_parameters_request.py` |
| `ActionDescribeEngineDefaultClusterParametersRequestDict` | `amazon_neptune/models/action_describe_engine_default_cluster_parameters_request.py` |

### client.operations.describe_engine_default_parameters

- **Route**: `POST /?Action=DescribeEngineDefaultParameters`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_engine_default_parameters(body: ActionDescribeEngineDefaultParametersRequest | ActionDescribeEngineDefaultParametersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeEngineDefaultParametersRequest` | `amazon_neptune/models/action_describe_engine_default_parameters_request.py` |
| `ActionDescribeEngineDefaultParametersRequestDict` | `amazon_neptune/models/action_describe_engine_default_parameters_request.py` |

### client.operations.describe_event_categories

- **Route**: `POST /?Action=DescribeEventCategories`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_event_categories(body: ActionDescribeEventCategoriesRequest | ActionDescribeEventCategoriesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeEventCategoriesRequest` | `amazon_neptune/models/action_describe_event_categories_request.py` |
| `ActionDescribeEventCategoriesRequestDict` | `amazon_neptune/models/action_describe_event_categories_request.py` |

### client.operations.describe_orderable_db_instance_options

- **Route**: `POST /?Action=DescribeOrderableDBInstanceOptions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_orderable_db_instance_options(body: ActionDescribeOrderableDbInstanceOptionsRequest | ActionDescribeOrderableDbInstanceOptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionDescribeOrderableDbInstanceOptionsRequest` | `amazon_neptune/models/action_describe_orderable_db_instance_options_request.py` |
| `ActionDescribeOrderableDbInstanceOptionsRequestDict` | `amazon_neptune/models/action_describe_orderable_db_instance_options_request.py` |

### client.operations.describe_valid_db_instance_modifications

- **Route**: `POST /?Action=DescribeValidDBInstanceModifications`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_valid_db_instance_modifications(body: ActionDescribeValidDbInstanceModificationsRequest | ActionDescribeValidDbInstanceModificationsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeValidDbInstanceModificationsErrorBody]`
- **Error**: `DescribeValidDbInstanceModificationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeValidDbInstanceModificationsRequest` | `amazon_neptune/models/action_describe_valid_db_instance_modifications_request.py` |
| `ActionDescribeValidDbInstanceModificationsRequestDict` | `amazon_neptune/models/action_describe_valid_db_instance_modifications_request.py` |
| `DescribeValidDbInstanceModificationsErrorBody` | `amazon_neptune/errors/describe_valid_db_instance_modifications_error.py` |

### client.operations.execute_fast_reset

- **Route**: `POST /system`
- **Auth**: `sigv4`
- **Server**: `default_amazon_neptune_open_cypher_api`
- **Signature**: `def execute_fast_reset(*, body: SystemRequest | SystemRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ExecuteFastResetOutput`
- **Returns (raw)**: `ApiResult[ExecuteFastResetOutput, ExecuteFastResetErrorBody]`
- **Error**: `ExecuteFastResetErrorBody` — **Case A (typed)**
- **Error arms**: `ConstraintViolationException` [400] · `NeptuneDbAccessDeniedException` [403] · `MethodNotAllowedException` [405] · `ClientTimeoutException` [408] · `TooManyRequestsException` [429] · `ServerShutdownException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SystemRequest` | `amazon_neptune/models/system_request.py` |
| `SystemRequestDict` | `amazon_neptune/models/system_request.py` |
| `ExecuteFastResetOutput` | `amazon_neptune/models/execute_fast_reset_output.py` |
| `ExecuteFastResetErrorBody` | `amazon_neptune/errors/execute_fast_reset_error.py` |
| `ConstraintViolationException` | `amazon_neptune/models/constraint_violation_exception.py` |
| `NeptuneDbAccessDeniedException` | `amazon_neptune/models/neptune_db_access_denied_exception.py` |
| `MethodNotAllowedException` | `amazon_neptune/models/method_not_allowed_exception.py` |
| `ClientTimeoutException` | `amazon_neptune/models/client_timeout_exception.py` |
| `TooManyRequestsException` | `amazon_neptune/models/too_many_requests_exception.py` |
| `ServerShutdownException` | `amazon_neptune/models/server_shutdown_exception.py` |

### client.operations.failover_db_cluster

- **Route**: `POST /?Action=FailoverDBCluster`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def failover_db_cluster(body: ActionFailoverDbClusterRequest | ActionFailoverDbClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, FailoverDbClusterErrorBody]`
- **Error**: `FailoverDbClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionFailoverDbClusterRequest` | `amazon_neptune/models/action_failover_db_cluster_request.py` |
| `ActionFailoverDbClusterRequestDict` | `amazon_neptune/models/action_failover_db_cluster_request.py` |
| `FailoverDbClusterErrorBody` | `amazon_neptune/errors/failover_db_cluster_error.py` |

### client.operations.failover_global_cluster

- **Route**: `POST /?Action=FailoverGlobalCluster`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def failover_global_cluster(body: ActionFailoverGlobalClusterRequest | ActionFailoverGlobalClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, FailoverGlobalClusterErrorBody]`
- **Error**: `FailoverGlobalClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionFailoverGlobalClusterRequest` | `amazon_neptune/models/action_failover_global_cluster_request.py` |
| `ActionFailoverGlobalClusterRequestDict` | `amazon_neptune/models/action_failover_global_cluster_request.py` |
| `FailoverGlobalClusterErrorBody` | `amazon_neptune/errors/failover_global_cluster_error.py` |

### client.operations.get_graph_summary

- **Route**: `GET /summary`
- **Auth**: `sigv4_neptune_graph`
- **Server**: `secondary`
- **Signature**: `def get_graph_summary(graph_identifier: str, *, mode: ModeOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `graph_identifier`
- **Params**: `mode` — query · `graph_identifier` — header `graphIdentifier`
- **Returns (parsed)**: `GetGraphSummaryOutput`
- **Returns (raw)**: `ApiResult[GetGraphSummaryOutput, GetGraphSummaryErrorBody]`
- **Error**: `GetGraphSummaryErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationExceptionAmazonNeptuneExporttasksApi` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ModeOrStr` | `amazon_neptune/models/enums/mode.py` |
| `GetGraphSummaryOutput` | `amazon_neptune/models/get_graph_summary_output.py` |
| `GetGraphSummaryErrorBody` | `amazon_neptune/errors/get_graph_summary_error.py` |
| `ValidationExceptionAmazonNeptuneExporttasksApi` | `amazon_neptune/models/validation_exception_amazon_neptune_exporttasks_api.py` |
| `AccessDeniedException` | `amazon_neptune/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_neptune/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_neptune/models/throttling_exception.py` |
| `InternalServerException` | `amazon_neptune/models/internal_server_exception.py` |

### client.operations.get_propertygraph_summary

- **Route**: `GET /propertygraph/statistics/summary`
- **Auth**: `sigv4`
- **Server**: `default_amazon_neptune_open_cypher_api`
- **Signature**: `def get_propertygraph_summary(*, mode: ModeVariantVcfqqeOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `mode` — query
- **Returns (parsed)**: `GetPropertygraphSummaryOutput`
- **Returns (raw)**: `ApiResult[GetPropertygraphSummaryOutput, GetPropertygraphSummaryErrorBody]`
- **Error**: `GetPropertygraphSummaryErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `NeptuneDbAccessDeniedException` [403] · `ClientTimeoutException` [408] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ModeVariantVcfqqeOrStr` | `amazon_neptune/models/enums/mode_variant_vcfqqe.py` |
| `GetPropertygraphSummaryOutput` | `amazon_neptune/models/get_propertygraph_summary_output.py` |
| `GetPropertygraphSummaryErrorBody` | `amazon_neptune/errors/get_propertygraph_summary_error.py` |
| `BadRequestException` | `amazon_neptune/models/bad_request_exception.py` |
| `NeptuneDbAccessDeniedException` | `amazon_neptune/models/neptune_db_access_denied_exception.py` |
| `ClientTimeoutException` | `amazon_neptune/models/client_timeout_exception.py` |
| `TooManyRequestsException` | `amazon_neptune/models/too_many_requests_exception.py` |

### client.operations.get_rdf_graph_summary

- **Route**: `GET /rdf/statistics/summary`
- **Auth**: `sigv4`
- **Server**: `default_amazon_neptune_open_cypher_api`
- **Signature**: `def get_rdf_graph_summary(*, mode: ModeVariantVcfqqeOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `mode` — query
- **Returns (parsed)**: `GetRdfGraphSummaryOutput`
- **Returns (raw)**: `ApiResult[GetRdfGraphSummaryOutput, GetRdfGraphSummaryErrorBody]`
- **Error**: `GetRdfGraphSummaryErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `NeptuneDbAccessDeniedException` [403] · `ClientTimeoutException` [408] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ModeVariantVcfqqeOrStr` | `amazon_neptune/models/enums/mode_variant_vcfqqe.py` |
| `GetRdfGraphSummaryOutput` | `amazon_neptune/models/get_rdf_graph_summary_output.py` |
| `GetRdfGraphSummaryErrorBody` | `amazon_neptune/errors/get_rdf_graph_summary_error.py` |
| `BadRequestException` | `amazon_neptune/models/bad_request_exception.py` |
| `NeptuneDbAccessDeniedException` | `amazon_neptune/models/neptune_db_access_denied_exception.py` |
| `ClientTimeoutException` | `amazon_neptune/models/client_timeout_exception.py` |
| `TooManyRequestsException` | `amazon_neptune/models/too_many_requests_exception.py` |

### client.operations.modify_db_cluster_snapshot_attribute

- **Route**: `POST /?Action=ModifyDBClusterSnapshotAttribute`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_db_cluster_snapshot_attribute(body: ActionModifyDbClusterSnapshotAttributeRequest | ActionModifyDbClusterSnapshotAttributeRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyDbClusterSnapshotAttributeErrorBody]`
- **Error**: `ModifyDbClusterSnapshotAttributeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionModifyDbClusterSnapshotAttributeRequest` | `amazon_neptune/models/action_modify_db_cluster_snapshot_attribute_request.py` |
| `ActionModifyDbClusterSnapshotAttributeRequestDict` | `amazon_neptune/models/action_modify_db_cluster_snapshot_attribute_request.py` |
| `ModifyDbClusterSnapshotAttributeErrorBody` | `amazon_neptune/errors/modify_db_cluster_snapshot_attribute_error.py` |

### client.operations.modify_db_subnet_group

- **Route**: `POST /?Action=ModifyDBSubnetGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_db_subnet_group(body: ActionModifyDbSubnetGroupRequest | ActionModifyDbSubnetGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyDbSubnetGroupErrorBody]`
- **Error**: `ModifyDbSubnetGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionModifyDbSubnetGroupRequest` | `amazon_neptune/models/action_modify_db_subnet_group_request.py` |
| `ActionModifyDbSubnetGroupRequestDict` | `amazon_neptune/models/action_modify_db_subnet_group_request.py` |
| `ModifyDbSubnetGroupErrorBody` | `amazon_neptune/errors/modify_db_subnet_group_error.py` |

### client.operations.promote_read_replica_db_cluster

- **Route**: `POST /?Action=PromoteReadReplicaDBCluster`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def promote_read_replica_db_cluster(body: ActionPromoteReadReplicaDbClusterRequest | ActionPromoteReadReplicaDbClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PromoteReadReplicaDbClusterErrorBody]`
- **Error**: `PromoteReadReplicaDbClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionPromoteReadReplicaDbClusterRequest` | `amazon_neptune/models/action_promote_read_replica_db_cluster_request.py` |
| `ActionPromoteReadReplicaDbClusterRequestDict` | `amazon_neptune/models/action_promote_read_replica_db_cluster_request.py` |
| `PromoteReadReplicaDbClusterErrorBody` | `amazon_neptune/errors/promote_read_replica_db_cluster_error.py` |

### client.operations.reboot_db_instance

- **Route**: `POST /?Action=RebootDBInstance`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def reboot_db_instance(body: ActionRebootDbInstanceRequest | ActionRebootDbInstanceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RebootDbInstanceErrorBody]`
- **Error**: `RebootDbInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionRebootDbInstanceRequest` | `amazon_neptune/models/action_reboot_db_instance_request.py` |
| `ActionRebootDbInstanceRequestDict` | `amazon_neptune/models/action_reboot_db_instance_request.py` |
| `RebootDbInstanceErrorBody` | `amazon_neptune/errors/reboot_db_instance_error.py` |

### client.operations.remove_from_global_cluster

- **Route**: `POST /?Action=RemoveFromGlobalCluster`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def remove_from_global_cluster(body: ActionRemoveFromGlobalClusterRequest | ActionRemoveFromGlobalClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RemoveFromGlobalClusterErrorBody]`
- **Error**: `RemoveFromGlobalClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionRemoveFromGlobalClusterRequest` | `amazon_neptune/models/action_remove_from_global_cluster_request.py` |
| `ActionRemoveFromGlobalClusterRequestDict` | `amazon_neptune/models/action_remove_from_global_cluster_request.py` |
| `RemoveFromGlobalClusterErrorBody` | `amazon_neptune/errors/remove_from_global_cluster_error.py` |

### client.operations.remove_source_identifier_from_subscription

- **Route**: `POST /?Action=RemoveSourceIdentifierFromSubscription`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def remove_source_identifier_from_subscription(body: ActionRemoveSourceIdentifierFromSubscriptionRequest | ActionRemoveSourceIdentifierFromSubscriptionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RemoveSourceIdentifierFromSubscriptionErrorBody]`
- **Error**: `RemoveSourceIdentifierFromSubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionRemoveSourceIdentifierFromSubscriptionRequest` | `amazon_neptune/models/action_remove_source_identifier_from_subscription_request.py` |
| `ActionRemoveSourceIdentifierFromSubscriptionRequestDict` | `amazon_neptune/models/action_remove_source_identifier_from_subscription_request.py` |
| `RemoveSourceIdentifierFromSubscriptionErrorBody` | `amazon_neptune/errors/remove_source_identifier_from_subscription_error.py` |

### client.operations.remove_tags_from_resource

- **Route**: `POST /?Action=RemoveTagsFromResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def remove_tags_from_resource(body: ActionRemoveTagsFromResourceRequest | ActionRemoveTagsFromResourceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RemoveTagsFromResourceErrorBody]`
- **Error**: `RemoveTagsFromResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionRemoveTagsFromResourceRequest` | `amazon_neptune/models/action_remove_tags_from_resource_request.py` |
| `ActionRemoveTagsFromResourceRequestDict` | `amazon_neptune/models/action_remove_tags_from_resource_request.py` |
| `RemoveTagsFromResourceErrorBody` | `amazon_neptune/errors/remove_tags_from_resource_error.py` |

### client.operations.start_graph

- **Route**: `POST /graphs/{graphIdentifier}/start`
- **Auth**: `sigv4_neptune_graph`
- **Server**: `secondary`
- **Signature**: `def start_graph(graph_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `graph_identifier`
- **Params**: `graph_identifier` — path `graphIdentifier`
- **Returns (parsed)**: `StartGraphOutput`
- **Returns (raw)**: `ApiResult[StartGraphOutput, StartGraphErrorBody]`
- **Error**: `StartGraphErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationExceptionAmazonNeptuneExporttasksApi` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StartGraphOutput` | `amazon_neptune/models/start_graph_output.py` |
| `StartGraphErrorBody` | `amazon_neptune/errors/start_graph_error.py` |
| `ValidationExceptionAmazonNeptuneExporttasksApi` | `amazon_neptune/models/validation_exception_amazon_neptune_exporttasks_api.py` |
| `ResourceNotFoundException` | `amazon_neptune/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_neptune/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_neptune/models/throttling_exception.py` |
| `InternalServerException` | `amazon_neptune/models/internal_server_exception.py` |

### client.operations.stop_graph

- **Route**: `POST /graphs/{graphIdentifier}/stop`
- **Auth**: `sigv4_neptune_graph`
- **Server**: `secondary`
- **Signature**: `def stop_graph(graph_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `graph_identifier`
- **Params**: `graph_identifier` — path `graphIdentifier`
- **Returns (parsed)**: `StopGraphOutput`
- **Returns (raw)**: `ApiResult[StopGraphOutput, StopGraphErrorBody]`
- **Error**: `StopGraphErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationExceptionAmazonNeptuneExporttasksApi` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopGraphOutput` | `amazon_neptune/models/stop_graph_output.py` |
| `StopGraphErrorBody` | `amazon_neptune/errors/stop_graph_error.py` |
| `ValidationExceptionAmazonNeptuneExporttasksApi` | `amazon_neptune/models/validation_exception_amazon_neptune_exporttasks_api.py` |
| `ResourceNotFoundException` | `amazon_neptune/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_neptune/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_neptune/models/throttling_exception.py` |
| `InternalServerException` | `amazon_neptune/models/internal_server_exception.py` |

### client.operations.switchover_global_cluster

- **Route**: `POST /?Action=SwitchoverGlobalCluster`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def switchover_global_cluster(body: ActionSwitchoverGlobalClusterRequest | ActionSwitchoverGlobalClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SwitchoverGlobalClusterErrorBody]`
- **Error**: `SwitchoverGlobalClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionSwitchoverGlobalClusterRequest` | `amazon_neptune/models/action_switchover_global_cluster_request.py` |
| `ActionSwitchoverGlobalClusterRequestDict` | `amazon_neptune/models/action_switchover_global_cluster_request.py` |
| `SwitchoverGlobalClusterErrorBody` | `amazon_neptune/errors/switchover_global_cluster_error.py` |

### client.operations.tag_resource

- **Route**: `POST /tags/{resourceArn}`
- **Auth**: `sigv4_neptune_graph`
- **Server**: `secondary`
- **Signature**: `def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `resourceArn` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationExceptionAmazonNeptuneExporttasksApi` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagsRequest` | `amazon_neptune/models/tags_request.py` |
| `TagsRequestDict` | `amazon_neptune/models/tags_request.py` |
| `TagResourceErrorBody` | `amazon_neptune/errors/tag_resource_error.py` |
| `ValidationExceptionAmazonNeptuneExporttasksApi` | `amazon_neptune/models/validation_exception_amazon_neptune_exporttasks_api.py` |
| `ResourceNotFoundException` | `amazon_neptune/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_neptune/models/throttling_exception.py` |
| `InternalServerException` | `amazon_neptune/models/internal_server_exception.py` |

### client.operations.untag_resource

- **Route**: `DELETE /tags/{resourceArn}`
- **Auth**: `sigv4_neptune_graph`
- **Server**: `secondary`
- **Signature**: `def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`, `tag_keys`
- **Params**: `resource_arn` — path `resourceArn` · `tag_keys` — query `tagKeys`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationExceptionAmazonNeptuneExporttasksApi` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UntagResourceErrorBody` | `amazon_neptune/errors/untag_resource_error.py` |
| `ValidationExceptionAmazonNeptuneExporttasksApi` | `amazon_neptune/models/validation_exception_amazon_neptune_exporttasks_api.py` |
| `ResourceNotFoundException` | `amazon_neptune/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_neptune/models/throttling_exception.py` |
| `InternalServerException` | `amazon_neptune/models/internal_server_exception.py` |

