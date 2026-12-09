<!-- Generated file — do not edit; regenerated with the SDK. -->

# OpenCypher — operations

Accessor: `client.open_cypher` · Source: `amazon_neptune/apis/open_cypher.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.open_cypher.cancel_open_cypher_query

- **Route**: `DELETE /opencypher/status/{queryId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_neptune_open_cypher_api`
- **Signature**: `def cancel_open_cypher_query(query_id: str, *, silent: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `query_id`
- **Params**: `query_id` — path `queryId` · `silent` — query
- **Returns (parsed)**: `CancelOpenCypherQueryOutput`
- **Returns (raw)**: `ApiResult[CancelOpenCypherQueryOutput, CancelOpenCypherQueryErrorBody]`
- **Error**: `CancelOpenCypherQueryErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `ClientTimeoutException` [408] · `TooManyRequestsException` [429] · `ConcurrentModificationException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CancelOpenCypherQueryOutput` | `amazon_neptune/models/cancel_open_cypher_query_output.py` |
| `CancelOpenCypherQueryErrorBody` | `amazon_neptune/errors/cancel_open_cypher_query_error.py` |
| `BadRequestException` | `amazon_neptune/models/bad_request_exception.py` |
| `ClientTimeoutException` | `amazon_neptune/models/client_timeout_exception.py` |
| `TooManyRequestsException` | `amazon_neptune/models/too_many_requests_exception.py` |
| `ConcurrentModificationException` | `amazon_neptune/models/concurrent_modification_exception.py` |

### client.open_cypher.execute_open_cypher_explain_query

- **Route**: `POST /opencypher/explain`
- **Auth**: `sigv4`
- **Server**: `default_amazon_neptune_open_cypher_api`
- **Signature**: `def execute_open_cypher_explain_query(*, body: OpencypherExplainRequest | OpencypherExplainRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ExecuteOpenCypherExplainQueryOutput`
- **Returns (raw)**: `ApiResult[ExecuteOpenCypherExplainQueryOutput, ExecuteOpenCypherExplainQueryErrorBody]`
- **Error**: `ExecuteOpenCypherExplainQueryErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `ClientTimeoutException` [408] · `TooManyRequestsException` [429] · `CancelledByMaintenanceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpencypherExplainRequest` | `amazon_neptune/models/opencypher_explain_request.py` |
| `OpencypherExplainRequestDict` | `amazon_neptune/models/opencypher_explain_request.py` |
| `ExecuteOpenCypherExplainQueryOutput` | `amazon_neptune/models/execute_open_cypher_explain_query_output.py` |
| `ExecuteOpenCypherExplainQueryErrorBody` | `amazon_neptune/errors/execute_open_cypher_explain_query_error.py` |
| `BadRequestException` | `amazon_neptune/models/bad_request_exception.py` |
| `ClientTimeoutException` | `amazon_neptune/models/client_timeout_exception.py` |
| `TooManyRequestsException` | `amazon_neptune/models/too_many_requests_exception.py` |
| `CancelledByMaintenanceException` | `amazon_neptune/models/cancelled_by_maintenance_exception.py` |

### client.open_cypher.execute_open_cypher_query

- **Route**: `POST /opencypher`
- **Auth**: `sigv4`
- **Server**: `default_amazon_neptune_open_cypher_api`
- **Signature**: `def execute_open_cypher_query(*, body: OpencypherRequest | OpencypherRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ExecuteOpenCypherQueryOutput`
- **Returns (raw)**: `ApiResult[ExecuteOpenCypherQueryOutput, ExecuteOpenCypherQueryErrorBody]`
- **Error**: `ExecuteOpenCypherQueryErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `ClientTimeoutException` [408] · `TooManyRequestsException` [429] · `CancelledByMaintenanceException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `OpencypherRequest` | `amazon_neptune/models/opencypher_request.py` |
| `OpencypherRequestDict` | `amazon_neptune/models/opencypher_request.py` |
| `ExecuteOpenCypherQueryOutput` | `amazon_neptune/models/execute_open_cypher_query_output.py` |
| `ExecuteOpenCypherQueryErrorBody` | `amazon_neptune/errors/execute_open_cypher_query_error.py` |
| `BadRequestException` | `amazon_neptune/models/bad_request_exception.py` |
| `ClientTimeoutException` | `amazon_neptune/models/client_timeout_exception.py` |
| `TooManyRequestsException` | `amazon_neptune/models/too_many_requests_exception.py` |
| `CancelledByMaintenanceException` | `amazon_neptune/models/cancelled_by_maintenance_exception.py` |

### client.open_cypher.get_open_cypher_query_status

- **Route**: `GET /opencypher/status/{queryId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_neptune_open_cypher_api`
- **Signature**: `def get_open_cypher_query_status(query_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `query_id`
- **Params**: `query_id` — path `queryId`
- **Returns (parsed)**: `GetOpenCypherQueryStatusOutput`
- **Returns (raw)**: `ApiResult[GetOpenCypherQueryStatusOutput, GetOpenCypherQueryStatusErrorBody]`
- **Error**: `GetOpenCypherQueryStatusErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `NeptuneDbAccessDeniedException` [403] · `ClientTimeoutException` [408] · `TooManyRequestsException` [429] · `ConcurrentModificationException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetOpenCypherQueryStatusOutput` | `amazon_neptune/models/get_open_cypher_query_status_output.py` |
| `GetOpenCypherQueryStatusErrorBody` | `amazon_neptune/errors/get_open_cypher_query_status_error.py` |
| `BadRequestException` | `amazon_neptune/models/bad_request_exception.py` |
| `NeptuneDbAccessDeniedException` | `amazon_neptune/models/neptune_db_access_denied_exception.py` |
| `ClientTimeoutException` | `amazon_neptune/models/client_timeout_exception.py` |
| `TooManyRequestsException` | `amazon_neptune/models/too_many_requests_exception.py` |
| `ConcurrentModificationException` | `amazon_neptune/models/concurrent_modification_exception.py` |

### client.open_cypher.list_open_cypher_queries

- **Route**: `GET /opencypher/status`
- **Auth**: `sigv4`
- **Server**: `default_amazon_neptune_open_cypher_api`
- **Signature**: `def list_open_cypher_queries(*, include_waiting: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `include_waiting` — query `includeWaiting`
- **Returns (parsed)**: `ListOpenCypherQueriesOutput`
- **Returns (raw)**: `ApiResult[ListOpenCypherQueriesOutput, ListOpenCypherQueriesErrorBody]`
- **Error**: `ListOpenCypherQueriesErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `NeptuneDbAccessDeniedException` [403] · `ClientTimeoutException` [408] · `TooManyRequestsException` [429] · `ConcurrentModificationException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListOpenCypherQueriesOutput` | `amazon_neptune/models/list_open_cypher_queries_output.py` |
| `ListOpenCypherQueriesErrorBody` | `amazon_neptune/errors/list_open_cypher_queries_error.py` |
| `BadRequestException` | `amazon_neptune/models/bad_request_exception.py` |
| `NeptuneDbAccessDeniedException` | `amazon_neptune/models/neptune_db_access_denied_exception.py` |
| `ClientTimeoutException` | `amazon_neptune/models/client_timeout_exception.py` |
| `TooManyRequestsException` | `amazon_neptune/models/too_many_requests_exception.py` |
| `ConcurrentModificationException` | `amazon_neptune/models/concurrent_modification_exception.py` |

