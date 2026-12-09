<!-- Generated file — do not edit; regenerated with the SDK. -->

# DbClusterEndpointApi — operations

Accessor: `client.db_cluster_endpoint_api` · Source: `amazon_neptune/apis/db_cluster_endpoint_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.db_cluster_endpoint_api.create_db_cluster_endpoint

- **Route**: `POST /?Action=CreateDBClusterEndpoint`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_db_cluster_endpoint(body: ActionCreateDbClusterEndpointRequest | ActionCreateDbClusterEndpointRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateDbClusterEndpointErrorBody]`
- **Error**: `CreateDbClusterEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateDbClusterEndpointRequest` | `amazon_neptune/models/action_create_db_cluster_endpoint_request.py` |
| `ActionCreateDbClusterEndpointRequestDict` | `amazon_neptune/models/action_create_db_cluster_endpoint_request.py` |
| `CreateDbClusterEndpointErrorBody` | `amazon_neptune/errors/create_db_cluster_endpoint_error.py` |

### client.db_cluster_endpoint_api.delete_db_cluster_endpoint

- **Route**: `POST /?Action=DeleteDBClusterEndpoint`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_db_cluster_endpoint(body: ActionDeleteDbClusterEndpointRequest | ActionDeleteDbClusterEndpointRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteDbClusterEndpointErrorBody]`
- **Error**: `DeleteDbClusterEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteDbClusterEndpointRequest` | `amazon_neptune/models/action_delete_db_cluster_endpoint_request.py` |
| `ActionDeleteDbClusterEndpointRequestDict` | `amazon_neptune/models/action_delete_db_cluster_endpoint_request.py` |
| `DeleteDbClusterEndpointErrorBody` | `amazon_neptune/errors/delete_db_cluster_endpoint_error.py` |

### client.db_cluster_endpoint_api.describe_db_cluster_endpoints

- **Route**: `POST /?Action=DescribeDBClusterEndpoints`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_db_cluster_endpoints(body: ActionDescribeDbClusterEndpointsRequest | ActionDescribeDbClusterEndpointsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeDbClusterEndpointsErrorBody]`
- **Error**: `DescribeDbClusterEndpointsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeDbClusterEndpointsRequest` | `amazon_neptune/models/action_describe_db_cluster_endpoints_request.py` |
| `ActionDescribeDbClusterEndpointsRequestDict` | `amazon_neptune/models/action_describe_db_cluster_endpoints_request.py` |
| `DescribeDbClusterEndpointsErrorBody` | `amazon_neptune/errors/describe_db_cluster_endpoints_error.py` |

### client.db_cluster_endpoint_api.modify_db_cluster_endpoint

- **Route**: `POST /?Action=ModifyDBClusterEndpoint`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_db_cluster_endpoint(body: ActionModifyDbClusterEndpointRequest | ActionModifyDbClusterEndpointRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyDbClusterEndpointErrorBody]`
- **Error**: `ModifyDbClusterEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionModifyDbClusterEndpointRequest` | `amazon_neptune/models/action_modify_db_cluster_endpoint_request.py` |
| `ActionModifyDbClusterEndpointRequestDict` | `amazon_neptune/models/action_modify_db_cluster_endpoint_request.py` |
| `ModifyDbClusterEndpointErrorBody` | `amazon_neptune/errors/modify_db_cluster_endpoint_error.py` |

