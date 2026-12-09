<!-- Generated file — do not edit; regenerated with the SDK. -->

# Storage — operations

Accessor: `client.storage` · Source: `amazon_neptune/apis/storage.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.storage.get_index_rebuild_status

- **Route**: `GET /storage/indexes/rebuilds/{rebuildId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_neptune_open_cypher_api`
- **Signature**: `def get_index_rebuild_status(rebuild_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `rebuild_id`
- **Params**: `rebuild_id` — path `rebuildId`
- **Returns (parsed)**: `GetIndexRebuildStatusOutput`
- **Returns (raw)**: `ApiResult[GetIndexRebuildStatusOutput, GetIndexRebuildStatusErrorBody]`
- **Error**: `GetIndexRebuildStatusErrorBody` — **Case A (typed)**
- **Error arms**: `ConstraintViolationException` [400] · `NeptuneDbAccessDeniedException` [403] · `MethodNotAllowedException` [405] · `ClientTimeoutException` [408] · `TooManyRequestsException` [429] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetIndexRebuildStatusOutput` | `amazon_neptune/models/get_index_rebuild_status_output.py` |
| `GetIndexRebuildStatusErrorBody` | `amazon_neptune/errors/get_index_rebuild_status_error.py` |
| `ConstraintViolationException` | `amazon_neptune/models/constraint_violation_exception.py` |
| `NeptuneDbAccessDeniedException` | `amazon_neptune/models/neptune_db_access_denied_exception.py` |
| `MethodNotAllowedException` | `amazon_neptune/models/method_not_allowed_exception.py` |
| `ClientTimeoutException` | `amazon_neptune/models/client_timeout_exception.py` |
| `TooManyRequestsException` | `amazon_neptune/models/too_many_requests_exception.py` |
| `InternalFailureException` | `amazon_neptune/models/internal_failure_exception.py` |

### client.storage.get_storage_info

- **Route**: `GET /storage/info`
- **Auth**: `sigv4`
- **Server**: `default_amazon_neptune_open_cypher_api`
- **Signature**: `def get_storage_info(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GetStorageOutput`
- **Returns (raw)**: `ApiResult[GetStorageOutput, GetStorageInfoErrorBody]`
- **Error**: `GetStorageInfoErrorBody` — **Case A (typed)**
- **Error arms**: `ConstraintViolationException` [400] · `NeptuneDbAccessDeniedException` [403] · `MethodNotAllowedException` [405] · `ClientTimeoutException` [408] · `TooManyRequestsException` [429] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetStorageOutput` | `amazon_neptune/models/get_storage_output.py` |
| `GetStorageInfoErrorBody` | `amazon_neptune/errors/get_storage_info_error.py` |
| `ConstraintViolationException` | `amazon_neptune/models/constraint_violation_exception.py` |
| `NeptuneDbAccessDeniedException` | `amazon_neptune/models/neptune_db_access_denied_exception.py` |
| `MethodNotAllowedException` | `amazon_neptune/models/method_not_allowed_exception.py` |
| `ClientTimeoutException` | `amazon_neptune/models/client_timeout_exception.py` |
| `TooManyRequestsException` | `amazon_neptune/models/too_many_requests_exception.py` |
| `InternalFailureException` | `amazon_neptune/models/internal_failure_exception.py` |

### client.storage.list_index_rebuilds

- **Route**: `GET /storage/indexes/rebuilds`
- **Auth**: `sigv4`
- **Server**: `default_amazon_neptune_open_cypher_api`
- **Signature**: `def list_index_rebuilds(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ListIndexRebuildsOutput`
- **Returns (raw)**: `ApiResult[ListIndexRebuildsOutput, ListIndexRebuildsErrorBody]`
- **Error**: `ListIndexRebuildsErrorBody` — **Case A (typed)**
- **Error arms**: `ConstraintViolationException` [400] · `NeptuneDbAccessDeniedException` [403] · `MethodNotAllowedException` [405] · `ClientTimeoutException` [408] · `TooManyRequestsException` [429] · `InternalFailureException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListIndexRebuildsOutput` | `amazon_neptune/models/list_index_rebuilds_output.py` |
| `ListIndexRebuildsErrorBody` | `amazon_neptune/errors/list_index_rebuilds_error.py` |
| `ConstraintViolationException` | `amazon_neptune/models/constraint_violation_exception.py` |
| `NeptuneDbAccessDeniedException` | `amazon_neptune/models/neptune_db_access_denied_exception.py` |
| `MethodNotAllowedException` | `amazon_neptune/models/method_not_allowed_exception.py` |
| `ClientTimeoutException` | `amazon_neptune/models/client_timeout_exception.py` |
| `TooManyRequestsException` | `amazon_neptune/models/too_many_requests_exception.py` |
| `InternalFailureException` | `amazon_neptune/models/internal_failure_exception.py` |

### client.storage.start_index_rebuild

- **Route**: `POST /storage/indexes/rebuilds`
- **Auth**: `sigv4`
- **Server**: `default_amazon_neptune_open_cypher_api`
- **Signature**: `def start_index_rebuild(*, scope: ScopeStartIndexRebuildOrStr | None = None, concurrency: int | None = None, write_buffer_size: WriteBufferSizeStartIndexRebuildOrStr | None = None, body: StorageIndexesRebuildsRequest | StorageIndexesRebuildsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `scope` — query · `concurrency` — query · `write_buffer_size` — query `writeBufferSize` · `body` — JSON body
- **Returns (parsed)**: `StartIndexRebuildOutput`
- **Returns (raw)**: `ApiResult[StartIndexRebuildOutput, StartIndexRebuildErrorBody]`
- **Error**: `StartIndexRebuildErrorBody` — **Case A (typed)**
- **Error arms**: `ConstraintViolationException` [400] · `NeptuneDbAccessDeniedException` [403] · `NeptuneDbResourceNotFoundException` [404] · `MethodNotAllowedException` [405] · `ClientTimeoutException` [408] · `TooManyRequestsException` [429] · `ConcurrentModificationException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ScopeStartIndexRebuildOrStr` | `amazon_neptune/models/enums/scope_start_index_rebuild.py` |
| `WriteBufferSizeStartIndexRebuildOrStr` | `amazon_neptune/models/enums/write_buffer_size_start_index_rebuild.py` |
| `StorageIndexesRebuildsRequest` | `amazon_neptune/models/storage_indexes_rebuilds_request.py` |
| `StorageIndexesRebuildsRequestDict` | `amazon_neptune/models/storage_indexes_rebuilds_request.py` |
| `StartIndexRebuildOutput` | `amazon_neptune/models/start_index_rebuild_output.py` |
| `StartIndexRebuildErrorBody` | `amazon_neptune/errors/start_index_rebuild_error.py` |
| `ConstraintViolationException` | `amazon_neptune/models/constraint_violation_exception.py` |
| `NeptuneDbAccessDeniedException` | `amazon_neptune/models/neptune_db_access_denied_exception.py` |
| `NeptuneDbResourceNotFoundException` | `amazon_neptune/models/neptune_db_resource_not_found_exception.py` |
| `MethodNotAllowedException` | `amazon_neptune/models/method_not_allowed_exception.py` |
| `ClientTimeoutException` | `amazon_neptune/models/client_timeout_exception.py` |
| `TooManyRequestsException` | `amazon_neptune/models/too_many_requests_exception.py` |
| `ConcurrentModificationException` | `amazon_neptune/models/concurrent_modification_exception.py` |

