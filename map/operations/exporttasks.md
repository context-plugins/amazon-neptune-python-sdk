<!-- Generated file — do not edit; regenerated with the SDK. -->

# Exporttasks — operations

Accessor: `client.exporttasks` · Source: `amazon_neptune/apis/exporttasks.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.exporttasks.cancel_export_task

- **Route**: `DELETE /exporttasks/{taskIdentifier}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def cancel_export_task(task_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_identifier`
- **Params**: `task_identifier` — path `taskIdentifier`
- **Returns (parsed)**: `CancelExportTaskOutput`
- **Returns (raw)**: `ApiResult[CancelExportTaskOutput, CancelExportTaskErrorBody]`
- **Error**: `CancelExportTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationExceptionAmazonNeptuneExporttasksApi` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CancelExportTaskOutput` | `amazon_neptune/models/cancel_export_task_output.py` |
| `CancelExportTaskErrorBody` | `amazon_neptune/errors/cancel_export_task_error.py` |
| `ValidationExceptionAmazonNeptuneExporttasksApi` | `amazon_neptune/models/validation_exception_amazon_neptune_exporttasks_api.py` |
| `ResourceNotFoundException` | `amazon_neptune/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_neptune/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_neptune/models/throttling_exception.py` |
| `InternalServerException` | `amazon_neptune/models/internal_server_exception.py` |

### client.exporttasks.get_export_task

- **Route**: `GET /exporttasks/{taskIdentifier}`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_export_task(task_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_identifier`
- **Params**: `task_identifier` — path `taskIdentifier`
- **Returns (parsed)**: `GetExportTaskOutput`
- **Returns (raw)**: `ApiResult[GetExportTaskOutput, GetExportTaskErrorBody]`
- **Error**: `GetExportTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationExceptionAmazonNeptuneExporttasksApi` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetExportTaskOutput` | `amazon_neptune/models/get_export_task_output.py` |
| `GetExportTaskErrorBody` | `amazon_neptune/errors/get_export_task_error.py` |
| `ValidationExceptionAmazonNeptuneExporttasksApi` | `amazon_neptune/models/validation_exception_amazon_neptune_exporttasks_api.py` |
| `ResourceNotFoundException` | `amazon_neptune/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_neptune/models/throttling_exception.py` |
| `InternalServerException` | `amazon_neptune/models/internal_server_exception.py` |

### client.exporttasks.list_export_tasks

- **Route**: `GET /exporttasks`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_export_tasks(*, graph_identifier: str | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `graph_identifier` — query `graphIdentifier` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListExportTasksOutput`
- **Returns (raw)**: `ApiResult[ListExportTasksOutput, ListExportTasksErrorBody]`
- **Error**: `ListExportTasksErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationExceptionAmazonNeptuneExporttasksApi` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListExportTasksOutput` | `amazon_neptune/models/list_export_tasks_output.py` |
| `ListExportTasksErrorBody` | `amazon_neptune/errors/list_export_tasks_error.py` |
| `ValidationExceptionAmazonNeptuneExporttasksApi` | `amazon_neptune/models/validation_exception_amazon_neptune_exporttasks_api.py` |
| `ResourceNotFoundException` | `amazon_neptune/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_neptune/models/throttling_exception.py` |
| `InternalServerException` | `amazon_neptune/models/internal_server_exception.py` |

### client.exporttasks.start_export_task

- **Route**: `POST /exporttasks`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def start_export_task(*, body: ExporttasksRequest | ExporttasksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartExportTaskOutput`
- **Returns (raw)**: `ApiResult[StartExportTaskOutput, StartExportTaskErrorBody]`
- **Error**: `StartExportTaskErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationExceptionAmazonNeptuneExporttasksApi` [400] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ExporttasksRequest` | `amazon_neptune/models/exporttasks_request.py` |
| `ExporttasksRequestDict` | `amazon_neptune/models/exporttasks_request.py` |
| `StartExportTaskOutput` | `amazon_neptune/models/start_export_task_output.py` |
| `StartExportTaskErrorBody` | `amazon_neptune/errors/start_export_task_error.py` |
| `ValidationExceptionAmazonNeptuneExporttasksApi` | `amazon_neptune/models/validation_exception_amazon_neptune_exporttasks_api.py` |
| `ResourceNotFoundException` | `amazon_neptune/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_neptune/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_neptune/models/throttling_exception.py` |
| `InternalServerException` | `amazon_neptune/models/internal_server_exception.py` |

