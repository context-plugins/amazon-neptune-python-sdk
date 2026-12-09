<!-- Generated file — do not edit; regenerated with the SDK. -->

# AmazonNeptuneManagementApi — operations

Accessor: `client.amazon_neptune_management_api` · Source: `amazon_neptune/apis/amazon_neptune_management_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.amazon_neptune_management_api.add_tags_to_resource

- **Route**: `POST /?Action=AddTagsToResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def add_tags_to_resource(body: ActionAddTagsToResourceRequest | ActionAddTagsToResourceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AddTagsToResourceErrorBody]`
- **Error**: `AddTagsToResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionAddTagsToResourceRequest` | `amazon_neptune/models/action_add_tags_to_resource_request.py` |
| `ActionAddTagsToResourceRequestDict` | `amazon_neptune/models/action_add_tags_to_resource_request.py` |
| `AddTagsToResourceErrorBody` | `amazon_neptune/errors/add_tags_to_resource_error.py` |

### client.amazon_neptune_management_api.list_tags_for_resource

- **Route**: `POST /?Action=ListTagsForResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_tags_for_resource(body: ActionListTagsForResourceRequest | ActionListTagsForResourceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListTagsForResourceRequest` | `amazon_neptune/models/action_list_tags_for_resource_request.py` |
| `ActionListTagsForResourceRequestDict` | `amazon_neptune/models/action_list_tags_for_resource_request.py` |
| `ListTagsForResourceErrorBody` | `amazon_neptune/errors/list_tags_for_resource_error.py` |

### client.amazon_neptune_management_api.list_tags_for_resource2

- **Route**: `GET /tags/{resourceArn}`
- **Auth**: `sigv4_neptune_graph`
- **Server**: `secondary`
- **Signature**: `def list_tags_for_resource2(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `resourceArn`
- **Returns (parsed)**: `ListTagsForResourceOutput`
- **Returns (raw)**: `ApiResult[ListTagsForResourceOutput, ListTagsForResource2ErrorBody]`
- **Error**: `ListTagsForResource2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTagsForResourceOutput` | `amazon_neptune/models/list_tags_for_resource_output.py` |
| `ListTagsForResource2ErrorBody` | `amazon_neptune/errors/list_tags_for_resource2_error.py` |
| `ValidationException` | `amazon_neptune/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_neptune/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_neptune/models/throttling_exception.py` |
| `InternalServerException` | `amazon_neptune/models/internal_server_exception.py` |

