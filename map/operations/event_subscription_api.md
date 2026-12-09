<!-- Generated file — do not edit; regenerated with the SDK. -->

# EventSubscriptionApi — operations

Accessor: `client.event_subscription_api` · Source: `amazon_neptune/apis/event_subscription_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.event_subscription_api.create_event_subscription

- **Route**: `POST /?Action=CreateEventSubscription`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_event_subscription(body: ActionCreateEventSubscriptionRequest | ActionCreateEventSubscriptionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateEventSubscriptionErrorBody]`
- **Error**: `CreateEventSubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateEventSubscriptionRequest` | `amazon_neptune/models/action_create_event_subscription_request.py` |
| `ActionCreateEventSubscriptionRequestDict` | `amazon_neptune/models/action_create_event_subscription_request.py` |
| `CreateEventSubscriptionErrorBody` | `amazon_neptune/errors/create_event_subscription_error.py` |

### client.event_subscription_api.delete_event_subscription

- **Route**: `POST /?Action=DeleteEventSubscription`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_event_subscription(body: ActionDeleteEventSubscriptionRequest | ActionDeleteEventSubscriptionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteEventSubscriptionErrorBody]`
- **Error**: `DeleteEventSubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteEventSubscriptionRequest` | `amazon_neptune/models/action_delete_event_subscription_request.py` |
| `ActionDeleteEventSubscriptionRequestDict` | `amazon_neptune/models/action_delete_event_subscription_request.py` |
| `DeleteEventSubscriptionErrorBody` | `amazon_neptune/errors/delete_event_subscription_error.py` |

### client.event_subscription_api.describe_event_subscriptions

- **Route**: `POST /?Action=DescribeEventSubscriptions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_event_subscriptions(body: ActionDescribeEventSubscriptionsRequest | ActionDescribeEventSubscriptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeEventSubscriptionsErrorBody]`
- **Error**: `DescribeEventSubscriptionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDescribeEventSubscriptionsRequest` | `amazon_neptune/models/action_describe_event_subscriptions_request.py` |
| `ActionDescribeEventSubscriptionsRequestDict` | `amazon_neptune/models/action_describe_event_subscriptions_request.py` |
| `DescribeEventSubscriptionsErrorBody` | `amazon_neptune/errors/describe_event_subscriptions_error.py` |

### client.event_subscription_api.modify_event_subscription

- **Route**: `POST /?Action=ModifyEventSubscription`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def modify_event_subscription(body: ActionModifyEventSubscriptionRequest | ActionModifyEventSubscriptionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyEventSubscriptionErrorBody]`
- **Error**: `ModifyEventSubscriptionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionModifyEventSubscriptionRequest` | `amazon_neptune/models/action_modify_event_subscription_request.py` |
| `ActionModifyEventSubscriptionRequestDict` | `amazon_neptune/models/action_modify_event_subscription_request.py` |
| `ModifyEventSubscriptionErrorBody` | `amazon_neptune/errors/modify_event_subscription_error.py` |

