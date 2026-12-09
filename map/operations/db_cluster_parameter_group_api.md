<!-- Generated file — do not edit; regenerated with the SDK. -->

# DbClusterParameterGroupApi — operations

Accessor: `client.db_cluster_parameter_group_api` · Source: `amazon_neptune/apis/db_cluster_parameter_group_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.db_cluster_parameter_group_api.create_db_cluster_parameter_group

- **Route**: `POST /?Action=CreateDBClusterParameterGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_db_cluster_parameter_group(body: ActionCreateDbClusterParameterGroupRequest | ActionCreateDbClusterParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDbClusterParameterGroupErrorBody]`
- **Error**: `CreateDbClusterParameterGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateDbClusterParameterGroupRequest` | `amazon_neptune/models/action_create_db_cluster_parameter_group_request.py` |
| `ActionCreateDbClusterParameterGroupRequestDict` | `amazon_neptune/models/action_create_db_cluster_parameter_group_request.py` |
| `CreateDbClusterParameterGroupErrorBody` | `amazon_neptune/errors/create_db_cluster_parameter_group_error.py` |

### client.db_cluster_parameter_group_api.delete_db_cluster_parameter_group

- **Route**: `POST /?Action=DeleteDBClusterParameterGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_db_cluster_parameter_group(body: ActionDeleteDbClusterParameterGroupRequest | ActionDeleteDbClusterParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDbClusterParameterGroupErrorBody]`
- **Error**: `DeleteDbClusterParameterGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteDbClusterParameterGroupRequest` | `amazon_neptune/models/action_delete_db_cluster_parameter_group_request.py` |
| `ActionDeleteDbClusterParameterGroupRequestDict` | `amazon_neptune/models/action_delete_db_cluster_parameter_group_request.py` |
| `DeleteDbClusterParameterGroupErrorBody` | `amazon_neptune/errors/delete_db_cluster_parameter_group_error.py` |

### client.db_cluster_parameter_group_api.describe_db_cluster_parameter_groups

- **Route**: `POST /?Action=DescribeDBClusterParameterGroups`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_db_cluster_parameter_groups(body: ActionDescribeDbClusterParameterGroupsRequest | ActionDescribeDbClusterParameterGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDbClusterParameterGroupsErrorBody]`
- **Error**: `DescribeDbClusterParameterGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeDbClusterParameterGroupsRequest` | `amazon_neptune/models/action_describe_db_cluster_parameter_groups_request.py` |
| `ActionDescribeDbClusterParameterGroupsRequestDict` | `amazon_neptune/models/action_describe_db_cluster_parameter_groups_request.py` |
| `DescribeDbClusterParameterGroupsErrorBody` | `amazon_neptune/errors/describe_db_cluster_parameter_groups_error.py` |

### client.db_cluster_parameter_group_api.modify_db_cluster_parameter_group

- **Route**: `POST /?Action=ModifyDBClusterParameterGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_db_cluster_parameter_group(body: ActionModifyDbClusterParameterGroupRequest | ActionModifyDbClusterParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyDbClusterParameterGroupErrorBody]`
- **Error**: `ModifyDbClusterParameterGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionModifyDbClusterParameterGroupRequest` | `amazon_neptune/models/action_modify_db_cluster_parameter_group_request.py` |
| `ActionModifyDbClusterParameterGroupRequestDict` | `amazon_neptune/models/action_modify_db_cluster_parameter_group_request.py` |
| `ModifyDbClusterParameterGroupErrorBody` | `amazon_neptune/errors/modify_db_cluster_parameter_group_error.py` |

### client.db_cluster_parameter_group_api.reset_db_cluster_parameter_group

- **Route**: `POST /?Action=ResetDBClusterParameterGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def reset_db_cluster_parameter_group(body: ActionResetDbClusterParameterGroupRequest | ActionResetDbClusterParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ResetDbClusterParameterGroupErrorBody]`
- **Error**: `ResetDbClusterParameterGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionResetDbClusterParameterGroupRequest` | `amazon_neptune/models/action_reset_db_cluster_parameter_group_request.py` |
| `ActionResetDbClusterParameterGroupRequestDict` | `amazon_neptune/models/action_reset_db_cluster_parameter_group_request.py` |
| `ResetDbClusterParameterGroupErrorBody` | `amazon_neptune/errors/reset_db_cluster_parameter_group_error.py` |

