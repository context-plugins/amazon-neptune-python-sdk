<!-- Generated file — do not edit; regenerated with the SDK. -->

# DbParameterGroupApi — operations

Accessor: `client.db_parameter_group_api` · Source: `amazon_neptune/apis/db_parameter_group_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.db_parameter_group_api.create_db_parameter_group

- **Route**: `POST /?Action=CreateDBParameterGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_db_parameter_group(body: ActionCreateDbParameterGroupRequest | ActionCreateDbParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDbParameterGroupErrorBody]`
- **Error**: `CreateDbParameterGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateDbParameterGroupRequest` | `amazon_neptune/models/action_create_db_parameter_group_request.py` |
| `ActionCreateDbParameterGroupRequestDict` | `amazon_neptune/models/action_create_db_parameter_group_request.py` |
| `CreateDbParameterGroupErrorBody` | `amazon_neptune/errors/create_db_parameter_group_error.py` |

### client.db_parameter_group_api.delete_db_parameter_group

- **Route**: `POST /?Action=DeleteDBParameterGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_db_parameter_group(body: ActionDeleteDbParameterGroupRequest | ActionDeleteDbParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDbParameterGroupErrorBody]`
- **Error**: `DeleteDbParameterGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteDbParameterGroupRequest` | `amazon_neptune/models/action_delete_db_parameter_group_request.py` |
| `ActionDeleteDbParameterGroupRequestDict` | `amazon_neptune/models/action_delete_db_parameter_group_request.py` |
| `DeleteDbParameterGroupErrorBody` | `amazon_neptune/errors/delete_db_parameter_group_error.py` |

### client.db_parameter_group_api.describe_db_parameter_groups

- **Route**: `POST /?Action=DescribeDBParameterGroups`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_db_parameter_groups(body: ActionDescribeDbParameterGroupsRequest | ActionDescribeDbParameterGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDbParameterGroupsErrorBody]`
- **Error**: `DescribeDbParameterGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeDbParameterGroupsRequest` | `amazon_neptune/models/action_describe_db_parameter_groups_request.py` |
| `ActionDescribeDbParameterGroupsRequestDict` | `amazon_neptune/models/action_describe_db_parameter_groups_request.py` |
| `DescribeDbParameterGroupsErrorBody` | `amazon_neptune/errors/describe_db_parameter_groups_error.py` |

### client.db_parameter_group_api.modify_db_parameter_group

- **Route**: `POST /?Action=ModifyDBParameterGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_db_parameter_group(body: ActionModifyDbParameterGroupRequest | ActionModifyDbParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyDbParameterGroupErrorBody]`
- **Error**: `ModifyDbParameterGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionModifyDbParameterGroupRequest` | `amazon_neptune/models/action_modify_db_parameter_group_request.py` |
| `ActionModifyDbParameterGroupRequestDict` | `amazon_neptune/models/action_modify_db_parameter_group_request.py` |
| `ModifyDbParameterGroupErrorBody` | `amazon_neptune/errors/modify_db_parameter_group_error.py` |

### client.db_parameter_group_api.reset_db_parameter_group

- **Route**: `POST /?Action=ResetDBParameterGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def reset_db_parameter_group(body: ActionResetDbParameterGroupRequest | ActionResetDbParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ResetDbParameterGroupErrorBody]`
- **Error**: `ResetDbParameterGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionResetDbParameterGroupRequest` | `amazon_neptune/models/action_reset_db_parameter_group_request.py` |
| `ActionResetDbParameterGroupRequestDict` | `amazon_neptune/models/action_reset_db_parameter_group_request.py` |
| `ResetDbParameterGroupErrorBody` | `amazon_neptune/errors/reset_db_parameter_group_error.py` |

