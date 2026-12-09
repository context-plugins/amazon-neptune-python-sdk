# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonNeptuneClient](amazon_neptune/client.py)

## AmazonNeptuneManagementApi

> Source: [AmazonNeptuneManagementApi](amazon_neptune/apis/amazon_neptune_management_api.py)

<details>
<summary><code>def add_tags_to_resource(body: ActionAddTagsToResourceRequest | ActionAddTagsToResourceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AddTagsToResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds metadata tags to an Amazon Neptune resource. These tags can also be used with cost allocation reporting to track cost associated with Amazon Neptune resources, or used in a Condition statement in an IAM policy for Amazon Neptune.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_neptune_management_api.with_raw_response.add_tags_to_resource(
    ActionAddTagsToResourceRequest(resource_name="some example string", tags=[TagModel()])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddTagsToResourceErrorBody
```

**Async**

```python
result = await async_client.amazon_neptune_management_api.with_raw_response.add_tags_to_resource(
    ActionAddTagsToResourceRequest(resource_name="some example string", tags=[TagModel()])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddTagsToResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionAddTagsToResourceRequest](amazon_neptune/models/action_add_tags_to_resource_request.py) \| [ActionAddTagsToResourceRequestDict](amazon_neptune/models/action_add_tags_to_resource_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [AddTagsToResourceErrorBody](amazon_neptune/errors/add_tags_to_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AddTagsToResourceErrorBody](amazon_neptune/errors/add_tags_to_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(body: ActionListTagsForResourceRequest | ActionListTagsForResourceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all tags on an Amazon Neptune resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_neptune_management_api.with_raw_response.list_tags_for_resource(
    ActionListTagsForResourceRequest(resource_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.amazon_neptune_management_api.with_raw_response.list_tags_for_resource(
    ActionListTagsForResourceRequest(resource_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionListTagsForResourceRequest](amazon_neptune/models/action_list_tags_for_resource_request.py) \| [ActionListTagsForResourceRequestDict](amazon_neptune/models/action_list_tags_for_resource_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [ListTagsForResourceErrorBody](amazon_neptune/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_neptune/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource2(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsForResourceOutput, ListTagsForResource2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists tags associated with a specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_neptune_management_api.with_raw_response.list_tags_for_resource2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResource2ErrorBody
```

**Async**

```python
result = await async_client.amazon_neptune_management_api.with_raw_response.list_tags_for_resource2(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResource2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;[ListTagsForResourceOutput](amazon_neptune/models/list_tags_for_resource_output.py), [ListTagsForResource2ErrorBody](amazon_neptune/errors/list_tags_for_resource2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsForResourceOutput](amazon_neptune/models/list_tags_for_resource_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResource2ErrorBody](amazon_neptune/errors/list_tags_for_resource2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_neptune/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_neptune/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_neptune/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_neptune/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DbClusterEndpointApi

> Source: [DbClusterEndpointApi](amazon_neptune/apis/db_cluster_endpoint_api.py)

<details>
<summary><code>def create_db_cluster_endpoint(body: ActionCreateDbClusterEndpointRequest | ActionCreateDbClusterEndpointRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDbClusterEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new custom endpoint and associates it with an Amazon Neptune DB cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_endpoint_api.with_raw_response.create_db_cluster_endpoint(
    ActionCreateDbClusterEndpointRequest(
        db_cluster_identifier="some example string",
        db_cluster_endpoint_identifier="some example string",
        endpoint_type="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDbClusterEndpointErrorBody
```

**Async**

```python
result = await async_client.db_cluster_endpoint_api.with_raw_response.create_db_cluster_endpoint(
    ActionCreateDbClusterEndpointRequest(
        db_cluster_identifier="some example string",
        db_cluster_endpoint_identifier="some example string",
        endpoint_type="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDbClusterEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateDbClusterEndpointRequest](amazon_neptune/models/action_create_db_cluster_endpoint_request.py) \| [ActionCreateDbClusterEndpointRequestDict](amazon_neptune/models/action_create_db_cluster_endpoint_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [CreateDbClusterEndpointErrorBody](amazon_neptune/errors/create_db_cluster_endpoint_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDbClusterEndpointErrorBody](amazon_neptune/errors/create_db_cluster_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_db_cluster_endpoint(body: ActionDeleteDbClusterEndpointRequest | ActionDeleteDbClusterEndpointRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDbClusterEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a custom endpoint and removes it from an Amazon Neptune DB cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_endpoint_api.with_raw_response.delete_db_cluster_endpoint(
    ActionDeleteDbClusterEndpointRequest(db_cluster_endpoint_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDbClusterEndpointErrorBody
```

**Async**

```python
result = await async_client.db_cluster_endpoint_api.with_raw_response.delete_db_cluster_endpoint(
    ActionDeleteDbClusterEndpointRequest(db_cluster_endpoint_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDbClusterEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteDbClusterEndpointRequest](amazon_neptune/models/action_delete_db_cluster_endpoint_request.py) \| [ActionDeleteDbClusterEndpointRequestDict](amazon_neptune/models/action_delete_db_cluster_endpoint_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [DeleteDbClusterEndpointErrorBody](amazon_neptune/errors/delete_db_cluster_endpoint_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDbClusterEndpointErrorBody](amazon_neptune/errors/delete_db_cluster_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_db_cluster_endpoints(body: ActionDescribeDbClusterEndpointsRequest | ActionDescribeDbClusterEndpointsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDbClusterEndpointsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about endpoints for an Amazon Neptune DB cluster. This operation can also return information for Amazon RDS clusters and Amazon DocDB clusters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_endpoint_api.with_raw_response.describe_db_cluster_endpoints(
    ActionDescribeDbClusterEndpointsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDbClusterEndpointsErrorBody
```

**Async**

```python
result = await async_client.db_cluster_endpoint_api.with_raw_response.describe_db_cluster_endpoints(
    ActionDescribeDbClusterEndpointsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDbClusterEndpointsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeDbClusterEndpointsRequest](amazon_neptune/models/action_describe_db_cluster_endpoints_request.py) \| [ActionDescribeDbClusterEndpointsRequestDict](amazon_neptune/models/action_describe_db_cluster_endpoints_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [DescribeDbClusterEndpointsErrorBody](amazon_neptune/errors/describe_db_cluster_endpoints_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDbClusterEndpointsErrorBody](amazon_neptune/errors/describe_db_cluster_endpoints_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_db_cluster_endpoint(body: ActionModifyDbClusterEndpointRequest | ActionModifyDbClusterEndpointRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyDbClusterEndpointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the properties of an endpoint in an Amazon Neptune DB cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_endpoint_api.with_raw_response.modify_db_cluster_endpoint(
    ActionModifyDbClusterEndpointRequest(db_cluster_endpoint_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyDbClusterEndpointErrorBody
```

**Async**

```python
result = await async_client.db_cluster_endpoint_api.with_raw_response.modify_db_cluster_endpoint(
    ActionModifyDbClusterEndpointRequest(db_cluster_endpoint_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyDbClusterEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyDbClusterEndpointRequest](amazon_neptune/models/action_modify_db_cluster_endpoint_request.py) \| [ActionModifyDbClusterEndpointRequestDict](amazon_neptune/models/action_modify_db_cluster_endpoint_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [ModifyDbClusterEndpointErrorBody](amazon_neptune/errors/modify_db_cluster_endpoint_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyDbClusterEndpointErrorBody](amazon_neptune/errors/modify_db_cluster_endpoint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DbClusterParameterGroupApi

> Source: [DbClusterParameterGroupApi](amazon_neptune/apis/db_cluster_parameter_group_api.py)

<details>
<summary><code>def create_db_cluster_parameter_group(body: ActionCreateDbClusterParameterGroupRequest | ActionCreateDbClusterParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDbClusterParameterGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new DB cluster parameter group. Parameters in a DB cluster parameter group apply to all of the instances in a DB cluster. A DB cluster parameter group is initially created with the default parameters for the database engine used by instances in the DB cluster. To provide custom values for any of the parameters, you must modify the group after creating it using ModifyDBClusterParameterGroup. Once you've created a DB cluster parameter group, you need to associate it with your DB cluster using ModifyDBCluster. When you associate a new DB cluster parameter group with a running DB cluster, you need to reboot the DB instances in the DB cluster without failover for the new DB cluster parameter group and associated settings to take effect. After you create a DB cluster parameter group, you should wait at least 5 minutes before creating your first DB cluster that uses that DB cluster parameter group as the default parameter group. This allows Amazon Neptune to fully complete the create action before the DB cluster parameter group is used as the default for a new DB cluster. This is especially important for parameters that are critical when creating the default database for a DB cl

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_parameter_group_api.with_raw_response.create_db_cluster_parameter_group(
    ActionCreateDbClusterParameterGroupRequest(
        db_cluster_parameter_group_name="some example string",
        db_parameter_group_family="some example string",
        description="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDbClusterParameterGroupErrorBody
```

**Async**

```python
result = await async_client.db_cluster_parameter_group_api.with_raw_response.create_db_cluster_parameter_group(
    ActionCreateDbClusterParameterGroupRequest(
        db_cluster_parameter_group_name="some example string",
        db_parameter_group_family="some example string",
        description="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDbClusterParameterGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateDbClusterParameterGroupRequest](amazon_neptune/models/action_create_db_cluster_parameter_group_request.py) \| [ActionCreateDbClusterParameterGroupRequestDict](amazon_neptune/models/action_create_db_cluster_parameter_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [CreateDbClusterParameterGroupErrorBody](amazon_neptune/errors/create_db_cluster_parameter_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDbClusterParameterGroupErrorBody](amazon_neptune/errors/create_db_cluster_parameter_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_db_cluster_parameter_group(body: ActionDeleteDbClusterParameterGroupRequest | ActionDeleteDbClusterParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDbClusterParameterGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a specified DB cluster parameter group. The DB cluster parameter group to be deleted can't be associated with any DB clusters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_parameter_group_api.with_raw_response.delete_db_cluster_parameter_group(
    ActionDeleteDbClusterParameterGroupRequest(db_cluster_parameter_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDbClusterParameterGroupErrorBody
```

**Async**

```python
result = await async_client.db_cluster_parameter_group_api.with_raw_response.delete_db_cluster_parameter_group(
    ActionDeleteDbClusterParameterGroupRequest(db_cluster_parameter_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDbClusterParameterGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteDbClusterParameterGroupRequest](amazon_neptune/models/action_delete_db_cluster_parameter_group_request.py) \| [ActionDeleteDbClusterParameterGroupRequestDict](amazon_neptune/models/action_delete_db_cluster_parameter_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [DeleteDbClusterParameterGroupErrorBody](amazon_neptune/errors/delete_db_cluster_parameter_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDbClusterParameterGroupErrorBody](amazon_neptune/errors/delete_db_cluster_parameter_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_db_cluster_parameter_groups(body: ActionDescribeDbClusterParameterGroupsRequest | ActionDescribeDbClusterParameterGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDbClusterParameterGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of DBClusterParameterGroup descriptions. If a DBClusterParameterGroupName parameter is specified, the list will contain only the description of the specified DB cluster parameter group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_parameter_group_api.with_raw_response.describe_db_cluster_parameter_groups(
    ActionDescribeDbClusterParameterGroupsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDbClusterParameterGroupsErrorBody
```

**Async**

```python
result = await async_client.db_cluster_parameter_group_api.with_raw_response.describe_db_cluster_parameter_groups(
    ActionDescribeDbClusterParameterGroupsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDbClusterParameterGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeDbClusterParameterGroupsRequest](amazon_neptune/models/action_describe_db_cluster_parameter_groups_request.py) \| [ActionDescribeDbClusterParameterGroupsRequestDict](amazon_neptune/models/action_describe_db_cluster_parameter_groups_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [DescribeDbClusterParameterGroupsErrorBody](amazon_neptune/errors/describe_db_cluster_parameter_groups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDbClusterParameterGroupsErrorBody](amazon_neptune/errors/describe_db_cluster_parameter_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_db_cluster_parameter_group(body: ActionModifyDbClusterParameterGroupRequest | ActionModifyDbClusterParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyDbClusterParameterGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the parameters of a DB cluster parameter group. To modify more than one parameter, submit a list of the following: ParameterName, ParameterValue, and ApplyMethod. A maximum of 20 parameters can be modified in a single request. Changes to dynamic parameters are applied immediately. Changes to static parameters require a reboot without failover to the DB cluster associated with the parameter group before the change can take effect. After you create a DB cluster parameter group, you should wait at least 5 minutes before creating your first DB cluster that uses that DB cluster parameter group as the default parameter group. This allows Amazon Neptune to fully complete the create action before the parameter group is used as the default for a new DB cluster. This is especially important for parameters that are critical when creating the default database for a DB cluster, such as the character set for the default database defined by the character_set_database parameter. You can use the Parameter Groups option of the Amazon Neptune console or the DescribeDBClusterParameters command to verify that your DB cluster parameter group has been created or modified.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_parameter_group_api.with_raw_response.modify_db_cluster_parameter_group(
    ActionModifyDbClusterParameterGroupRequest(
        db_cluster_parameter_group_name="some example string", parameters=[Parameter()]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyDbClusterParameterGroupErrorBody
```

**Async**

```python
result = await async_client.db_cluster_parameter_group_api.with_raw_response.modify_db_cluster_parameter_group(
    ActionModifyDbClusterParameterGroupRequest(
        db_cluster_parameter_group_name="some example string", parameters=[Parameter()]
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyDbClusterParameterGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyDbClusterParameterGroupRequest](amazon_neptune/models/action_modify_db_cluster_parameter_group_request.py) \| [ActionModifyDbClusterParameterGroupRequestDict](amazon_neptune/models/action_modify_db_cluster_parameter_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [ModifyDbClusterParameterGroupErrorBody](amazon_neptune/errors/modify_db_cluster_parameter_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyDbClusterParameterGroupErrorBody](amazon_neptune/errors/modify_db_cluster_parameter_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reset_db_cluster_parameter_group(body: ActionResetDbClusterParameterGroupRequest | ActionResetDbClusterParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ResetDbClusterParameterGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the parameters of a DB cluster parameter group to the default value. To reset specific parameters submit a list of the following: ParameterName and ApplyMethod. To reset the entire DB cluster parameter group, specify the DBClusterParameterGroupName and ResetAllParameters parameters. When resetting the entire group, dynamic parameters are updated immediately and static parameters are set to pending-reboot to take effect on the next DB instance restart or RebootDBInstance request. You must call RebootDBInstance for every DB instance in your DB cluster that you want the updated static parameter to apply to.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_cluster_parameter_group_api.with_raw_response.reset_db_cluster_parameter_group(
    ActionResetDbClusterParameterGroupRequest(db_cluster_parameter_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResetDbClusterParameterGroupErrorBody
```

**Async**

```python
result = await async_client.db_cluster_parameter_group_api.with_raw_response.reset_db_cluster_parameter_group(
    ActionResetDbClusterParameterGroupRequest(db_cluster_parameter_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResetDbClusterParameterGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionResetDbClusterParameterGroupRequest](amazon_neptune/models/action_reset_db_cluster_parameter_group_request.py) \| [ActionResetDbClusterParameterGroupRequestDict](amazon_neptune/models/action_reset_db_cluster_parameter_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [ResetDbClusterParameterGroupErrorBody](amazon_neptune/errors/reset_db_cluster_parameter_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ResetDbClusterParameterGroupErrorBody](amazon_neptune/errors/reset_db_cluster_parameter_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DbParameterGroupApi

> Source: [DbParameterGroupApi](amazon_neptune/apis/db_parameter_group_api.py)

<details>
<summary><code>def create_db_parameter_group(body: ActionCreateDbParameterGroupRequest | ActionCreateDbParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateDbParameterGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new DB parameter group. A DB parameter group is initially created with the default parameters for the database engine used by the DB instance. To provide custom values for any of the parameters, you must modify the group after creating it using ModifyDBParameterGroup. Once you've created a DB parameter group, you need to associate it with your DB instance using ModifyDBInstance. When you associate a new DB parameter group with a running DB instance, you need to reboot the DB instance without failover for the new DB parameter group and associated settings to take effect. After you create a DB parameter group, you should wait at least 5 minutes before creating your first DB instance that uses that DB parameter group as the default parameter group. This allows Amazon Neptune to fully complete the create action before the parameter group is used as the default for a new DB instance. This is especially important for parameters that are critical when creating the default database for a DB instance, such as the character set for the default database defined by the character_set_database parameter. You can use the Parameter Groups option of the Amazon Neptune console or the Descr

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_parameter_group_api.with_raw_response.create_db_parameter_group(
    ActionCreateDbParameterGroupRequest(
        db_parameter_group_name="some example string",
        db_parameter_group_family="some example string",
        description="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDbParameterGroupErrorBody
```

**Async**

```python
result = await async_client.db_parameter_group_api.with_raw_response.create_db_parameter_group(
    ActionCreateDbParameterGroupRequest(
        db_parameter_group_name="some example string",
        db_parameter_group_family="some example string",
        description="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDbParameterGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateDbParameterGroupRequest](amazon_neptune/models/action_create_db_parameter_group_request.py) \| [ActionCreateDbParameterGroupRequestDict](amazon_neptune/models/action_create_db_parameter_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [CreateDbParameterGroupErrorBody](amazon_neptune/errors/create_db_parameter_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateDbParameterGroupErrorBody](amazon_neptune/errors/create_db_parameter_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_db_parameter_group(body: ActionDeleteDbParameterGroupRequest | ActionDeleteDbParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDbParameterGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a specified DBParameterGroup. The DBParameterGroup to be deleted can't be associated with any DB instances.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_parameter_group_api.with_raw_response.delete_db_parameter_group(
    ActionDeleteDbParameterGroupRequest(db_parameter_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDbParameterGroupErrorBody
```

**Async**

```python
result = await async_client.db_parameter_group_api.with_raw_response.delete_db_parameter_group(
    ActionDeleteDbParameterGroupRequest(db_parameter_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDbParameterGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteDbParameterGroupRequest](amazon_neptune/models/action_delete_db_parameter_group_request.py) \| [ActionDeleteDbParameterGroupRequestDict](amazon_neptune/models/action_delete_db_parameter_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [DeleteDbParameterGroupErrorBody](amazon_neptune/errors/delete_db_parameter_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDbParameterGroupErrorBody](amazon_neptune/errors/delete_db_parameter_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_db_parameter_groups(body: ActionDescribeDbParameterGroupsRequest | ActionDescribeDbParameterGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDbParameterGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of DBParameterGroup descriptions. If a DBParameterGroupName is specified, the list will contain only the description of the specified DB parameter group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_parameter_group_api.with_raw_response.describe_db_parameter_groups(
    ActionDescribeDbParameterGroupsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDbParameterGroupsErrorBody
```

**Async**

```python
result = await async_client.db_parameter_group_api.with_raw_response.describe_db_parameter_groups(
    ActionDescribeDbParameterGroupsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDbParameterGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeDbParameterGroupsRequest](amazon_neptune/models/action_describe_db_parameter_groups_request.py) \| [ActionDescribeDbParameterGroupsRequestDict](amazon_neptune/models/action_describe_db_parameter_groups_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [DescribeDbParameterGroupsErrorBody](amazon_neptune/errors/describe_db_parameter_groups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDbParameterGroupsErrorBody](amazon_neptune/errors/describe_db_parameter_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_db_parameter_group(body: ActionModifyDbParameterGroupRequest | ActionModifyDbParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyDbParameterGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the parameters of a DB parameter group. To modify more than one parameter, submit a list of the following: ParameterName, ParameterValue, and ApplyMethod. A maximum of 20 parameters can be modified in a single request. Changes to dynamic parameters are applied immediately. Changes to static parameters require a reboot without failover to the DB instance associated with the parameter group before the change can take effect. After you modify a DB parameter group, you should wait at least 5 minutes before creating your first DB instance that uses that DB parameter group as the default parameter group. This allows Amazon Neptune to fully complete the modify action before the parameter group is used as the default for a new DB instance. This is especially important for parameters that are critical when creating the default database for a DB instance, such as the character set for the default database defined by the character_set_database parameter. You can use the Parameter Groups option of the Amazon Neptune console or the DescribeDBParameters command to verify that your DB parameter group has been created or modified.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_parameter_group_api.with_raw_response.modify_db_parameter_group(
    ActionModifyDbParameterGroupRequest(db_parameter_group_name="some example string", parameters=[Parameter()])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyDbParameterGroupErrorBody
```

**Async**

```python
result = await async_client.db_parameter_group_api.with_raw_response.modify_db_parameter_group(
    ActionModifyDbParameterGroupRequest(db_parameter_group_name="some example string", parameters=[Parameter()])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyDbParameterGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyDbParameterGroupRequest](amazon_neptune/models/action_modify_db_parameter_group_request.py) \| [ActionModifyDbParameterGroupRequestDict](amazon_neptune/models/action_modify_db_parameter_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [ModifyDbParameterGroupErrorBody](amazon_neptune/errors/modify_db_parameter_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyDbParameterGroupErrorBody](amazon_neptune/errors/modify_db_parameter_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reset_db_parameter_group(body: ActionResetDbParameterGroupRequest | ActionResetDbParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ResetDbParameterGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the parameters of a DB parameter group to the engine/system default value. To reset specific parameters, provide a list of the following: ParameterName and ApplyMethod. To reset the entire DB parameter group, specify the DBParameterGroup name and ResetAllParameters parameters. When resetting the entire group, dynamic parameters are updated immediately and static parameters are set to pending-reboot to take effect on the next DB instance restart or RebootDBInstance request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.db_parameter_group_api.with_raw_response.reset_db_parameter_group(
    ActionResetDbParameterGroupRequest(db_parameter_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResetDbParameterGroupErrorBody
```

**Async**

```python
result = await async_client.db_parameter_group_api.with_raw_response.reset_db_parameter_group(
    ActionResetDbParameterGroupRequest(db_parameter_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResetDbParameterGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionResetDbParameterGroupRequest](amazon_neptune/models/action_reset_db_parameter_group_request.py) \| [ActionResetDbParameterGroupRequestDict](amazon_neptune/models/action_reset_db_parameter_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [ResetDbParameterGroupErrorBody](amazon_neptune/errors/reset_db_parameter_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ResetDbParameterGroupErrorBody](amazon_neptune/errors/reset_db_parameter_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## EventSubscriptionApi

> Source: [EventSubscriptionApi](amazon_neptune/apis/event_subscription_api.py)

<details>
<summary><code>def create_event_subscription(body: ActionCreateEventSubscriptionRequest | ActionCreateEventSubscriptionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateEventSubscriptionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an event notification subscription. This action requires a topic ARN (Amazon Resource Name) created by either the Neptune console, the SNS console, or the SNS API. To obtain an ARN with SNS, you must create a topic in Amazon SNS and subscribe to the topic. The ARN is displayed in the SNS console. You can specify the type of source (SourceType) you want to be notified of, provide a list of Neptune sources (SourceIds) that triggers the events, and provide a list of event categories (EventCategories) for events you want to be notified of. For example, you can specify SourceType = db-instance, SourceIds = mydbinstance1, mydbinstance2 and EventCategories = Availability, Backup. If you specify both the SourceType and SourceIds, such as SourceType = db-instance and SourceIdentifier = myDBInstance1, you are notified of all the db-instance events for the specified source. If you specify a SourceType but do not specify a SourceIdentifier, you receive notice of the events for that source type for all your Neptune sources. If you do not specify either the SourceType nor the SourceIdentifier, you are notified of events generated from all Neptune sources belonging to your customer accoun

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_subscription_api.with_raw_response.create_event_subscription(
    ActionCreateEventSubscriptionRequest(subscription_name="some example string", sns_topic_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEventSubscriptionErrorBody
```

**Async**

```python
result = await async_client.event_subscription_api.with_raw_response.create_event_subscription(
    ActionCreateEventSubscriptionRequest(subscription_name="some example string", sns_topic_arn="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEventSubscriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCreateEventSubscriptionRequest](amazon_neptune/models/action_create_event_subscription_request.py) \| [ActionCreateEventSubscriptionRequestDict](amazon_neptune/models/action_create_event_subscription_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [CreateEventSubscriptionErrorBody](amazon_neptune/errors/create_event_subscription_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateEventSubscriptionErrorBody](amazon_neptune/errors/create_event_subscription_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_event_subscription(body: ActionDeleteEventSubscriptionRequest | ActionDeleteEventSubscriptionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteEventSubscriptionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an event notification subscription.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_subscription_api.with_raw_response.delete_event_subscription(
    ActionDeleteEventSubscriptionRequest(subscription_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEventSubscriptionErrorBody
```

**Async**

```python
result = await async_client.event_subscription_api.with_raw_response.delete_event_subscription(
    ActionDeleteEventSubscriptionRequest(subscription_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEventSubscriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteEventSubscriptionRequest](amazon_neptune/models/action_delete_event_subscription_request.py) \| [ActionDeleteEventSubscriptionRequestDict](amazon_neptune/models/action_delete_event_subscription_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [DeleteEventSubscriptionErrorBody](amazon_neptune/errors/delete_event_subscription_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteEventSubscriptionErrorBody](amazon_neptune/errors/delete_event_subscription_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_event_subscriptions(body: ActionDescribeEventSubscriptionsRequest | ActionDescribeEventSubscriptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeEventSubscriptionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all the subscription descriptions for a customer account. The description for a subscription includes SubscriptionName, SNSTopicARN, CustomerID, SourceType, SourceID, CreationTime, and Status. If you specify a SubscriptionName, lists the description for that subscription.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_subscription_api.with_raw_response.describe_event_subscriptions(
    ActionDescribeEventSubscriptionsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventSubscriptionsErrorBody
```

**Async**

```python
result = await async_client.event_subscription_api.with_raw_response.describe_event_subscriptions(
    ActionDescribeEventSubscriptionsRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeEventSubscriptionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeEventSubscriptionsRequest](amazon_neptune/models/action_describe_event_subscriptions_request.py) \| [ActionDescribeEventSubscriptionsRequestDict](amazon_neptune/models/action_describe_event_subscriptions_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [DescribeEventSubscriptionsErrorBody](amazon_neptune/errors/describe_event_subscriptions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeEventSubscriptionsErrorBody](amazon_neptune/errors/describe_event_subscriptions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_event_subscription(body: ActionModifyEventSubscriptionRequest | ActionModifyEventSubscriptionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyEventSubscriptionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies an existing event notification subscription. Note that you can't modify the source identifiers using this call; to change source identifiers for a subscription, use the AddSourceIdentifierToSubscription and RemoveSourceIdentifierFromSubscription calls. You can see a list of the event categories for a given SourceType by using the DescribeEventCategories action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.event_subscription_api.with_raw_response.modify_event_subscription(
    ActionModifyEventSubscriptionRequest(subscription_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyEventSubscriptionErrorBody
```

**Async**

```python
result = await async_client.event_subscription_api.with_raw_response.modify_event_subscription(
    ActionModifyEventSubscriptionRequest(subscription_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyEventSubscriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyEventSubscriptionRequest](amazon_neptune/models/action_modify_event_subscription_request.py) \| [ActionModifyEventSubscriptionRequestDict](amazon_neptune/models/action_modify_event_subscription_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [ModifyEventSubscriptionErrorBody](amazon_neptune/errors/modify_event_subscription_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyEventSubscriptionErrorBody](amazon_neptune/errors/modify_event_subscription_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Exporttasks

> Source: [Exporttasks](amazon_neptune/apis/exporttasks.py)

<details>
<summary><code>def cancel_export_task(task_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CancelExportTaskOutput, CancelExportTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancel the specified export task.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.exporttasks.with_raw_response.cancel_export_task("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelExportTaskOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelExportTaskErrorBody
```

**Async**

```python
result = await async_client.exporttasks.with_raw_response.cancel_export_task("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelExportTaskOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelExportTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>task_identifier</code> | <code>str</code> | The unique identifier of the export task. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;[CancelExportTaskOutput](amazon_neptune/models/cancel_export_task_output.py), [CancelExportTaskErrorBody](amazon_neptune/errors/cancel_export_task_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CancelExportTaskOutput](amazon_neptune/models/cancel_export_task_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CancelExportTaskErrorBody](amazon_neptune/errors/cancel_export_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationExceptionAmazonNeptuneExporttasksApi](amazon_neptune/models/validation_exception_amazon_neptune_exporttasks_api.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_neptune/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_neptune/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_neptune/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_neptune/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_export_task(task_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetExportTaskOutput, GetExportTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a specified export task.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.exporttasks.with_raw_response.get_export_task("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetExportTaskOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetExportTaskErrorBody
```

**Async**

```python
result = await async_client.exporttasks.with_raw_response.get_export_task("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetExportTaskOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetExportTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>task_identifier</code> | <code>str</code> | The unique identifier of the export task. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;[GetExportTaskOutput](amazon_neptune/models/get_export_task_output.py), [GetExportTaskErrorBody](amazon_neptune/errors/get_export_task_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetExportTaskOutput](amazon_neptune/models/get_export_task_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetExportTaskErrorBody](amazon_neptune/errors/get_export_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationExceptionAmazonNeptuneExporttasksApi](amazon_neptune/models/validation_exception_amazon_neptune_exporttasks_api.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_neptune/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_neptune/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_neptune/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_export_tasks(*, graph_identifier: str | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListExportTasksOutput, ListExportTasksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of export tasks.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.exporttasks.with_raw_response.list_export_tasks()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListExportTasksOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListExportTasksErrorBody
```

**Async**

```python
result = await async_client.exporttasks.with_raw_response.list_export_tasks()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListExportTasksOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListExportTasksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>graph_identifier</code> | <code>str \| None</code> | The unique identifier of the Neptune Analytics graph.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | Pagination token used to paginate input.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of export tasks to return.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;[ListExportTasksOutput](amazon_neptune/models/list_export_tasks_output.py), [ListExportTasksErrorBody](amazon_neptune/errors/list_export_tasks_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListExportTasksOutput](amazon_neptune/models/list_export_tasks_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListExportTasksErrorBody](amazon_neptune/errors/list_export_tasks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationExceptionAmazonNeptuneExporttasksApi](amazon_neptune/models/validation_exception_amazon_neptune_exporttasks_api.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_neptune/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_neptune/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_neptune/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_export_task(*, body: ExporttasksRequest | ExporttasksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartExportTaskOutput, StartExportTaskErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Export data from an existing Neptune Analytics graph to Amazon S3. The graph state should be AVAILABLE.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.exporttasks.with_raw_response.start_export_task()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartExportTaskOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartExportTaskErrorBody
```

**Async**

```python
result = await async_client.exporttasks.with_raw_response.start_export_task()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartExportTaskOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartExportTaskErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ExporttasksRequest](amazon_neptune/models/exporttasks_request.py) \| [ExporttasksRequestDict](amazon_neptune/models/exporttasks_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;[StartExportTaskOutput](amazon_neptune/models/start_export_task_output.py), [StartExportTaskErrorBody](amazon_neptune/errors/start_export_task_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartExportTaskOutput](amazon_neptune/models/start_export_task_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartExportTaskErrorBody](amazon_neptune/errors/start_export_task_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationExceptionAmazonNeptuneExporttasksApi](amazon_neptune/models/validation_exception_amazon_neptune_exporttasks_api.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_neptune/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_neptune/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_neptune/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_neptune/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## OpenCypher

> Source: [OpenCypher](amazon_neptune/apis/open_cypher.py)

<details>
<summary><code>def cancel_open_cypher_query(query_id: str, *, silent: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CancelOpenCypherQueryOutput, CancelOpenCypherQueryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels a specified openCypher query. See Neptune openCypher status endpoint for more information. When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the neptune-db:CancelQuery IAM action in that cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_cypher.with_raw_response.cancel_open_cypher_query("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelOpenCypherQueryOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelOpenCypherQueryErrorBody
```

**Async**

```python
result = await async_client.open_cypher.with_raw_response.cancel_open_cypher_query("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelOpenCypherQueryOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelOpenCypherQueryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>query_id</code> | <code>str</code> | The unique ID of the openCypher query to cancel. |
| <code>silent</code> | <code>bool \| None</code> | If set to TRUE, causes the cancelation of the openCypher query to happen silently.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;[CancelOpenCypherQueryOutput](amazon_neptune/models/cancel_open_cypher_query_output.py), [CancelOpenCypherQueryErrorBody](amazon_neptune/errors/cancel_open_cypher_query_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CancelOpenCypherQueryOutput](amazon_neptune/models/cancel_open_cypher_query_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CancelOpenCypherQueryErrorBody](amazon_neptune/errors/cancel_open_cypher_query_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_neptune/models/bad_request_exception.py)</code> |
| 408 | <code>[ClientTimeoutException](amazon_neptune/models/client_timeout_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_neptune/models/too_many_requests_exception.py)</code> |
| 500 | <code>[ConcurrentModificationException](amazon_neptune/models/concurrent_modification_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def execute_open_cypher_explain_query(*, body: OpencypherExplainRequest | OpencypherExplainRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ExecuteOpenCypherExplainQueryOutput, ExecuteOpenCypherExplainQueryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Executes an openCypher explain request. See The openCypher explain feature for more information. When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the neptune-db:ReadDataViaQuery IAM action in that cluster. Note that the neptune-db:QueryLanguage:OpenCypher IAM condition key can be used in the policy document to restrict the use of openCypher queries (see Condition keys available in Neptune IAM data-access policy statements).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_cypher.with_raw_response.execute_open_cypher_explain_query()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ExecuteOpenCypherExplainQueryOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExecuteOpenCypherExplainQueryErrorBody
```

**Async**

```python
result = await async_client.open_cypher.with_raw_response.execute_open_cypher_explain_query()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ExecuteOpenCypherExplainQueryOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExecuteOpenCypherExplainQueryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OpencypherExplainRequest](amazon_neptune/models/opencypher_explain_request.py) \| [OpencypherExplainRequestDict](amazon_neptune/models/opencypher_explain_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;[ExecuteOpenCypherExplainQueryOutput](amazon_neptune/models/execute_open_cypher_explain_query_output.py), [ExecuteOpenCypherExplainQueryErrorBody](amazon_neptune/errors/execute_open_cypher_explain_query_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ExecuteOpenCypherExplainQueryOutput](amazon_neptune/models/execute_open_cypher_explain_query_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ExecuteOpenCypherExplainQueryErrorBody](amazon_neptune/errors/execute_open_cypher_explain_query_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_neptune/models/bad_request_exception.py)</code> |
| 408 | <code>[ClientTimeoutException](amazon_neptune/models/client_timeout_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_neptune/models/too_many_requests_exception.py)</code> |
| 500 | <code>[CancelledByMaintenanceException](amazon_neptune/models/cancelled_by_maintenance_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def execute_open_cypher_query(*, body: OpencypherRequest | OpencypherRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ExecuteOpenCypherQueryOutput, ExecuteOpenCypherQueryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Executes an openCypher query. See Accessing the Neptune Graph with openCypher for more information. Neptune supports building graph applications using openCypher, which is currently one of the most popular query languages among developers working with graph databases. Developers, business analysts, and data scientists like openCypher's declarative, SQL-inspired syntax because it provides a familiar structure in which to querying property graphs. The openCypher language was originally developed by Neo4j, then open-sourced in 2015 and contributed to the openCypher project under an Apache 2 open-source license. Note that when invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows one of the following IAM actions in that cluster, depending on the query: neptune-db:ReadDataViaQuery neptune-db:WriteDataViaQuery neptune-db:DeleteDataViaQuery Note also that the neptune-db:QueryLanguage:OpenCypher IAM condition key can be used in the policy document to restrict the use of openCypher queries (see Condition keys available in Neptune IAM data-access policy statements).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_cypher.with_raw_response.execute_open_cypher_query()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ExecuteOpenCypherQueryOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExecuteOpenCypherQueryErrorBody
```

**Async**

```python
result = await async_client.open_cypher.with_raw_response.execute_open_cypher_query()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ExecuteOpenCypherQueryOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExecuteOpenCypherQueryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[OpencypherRequest](amazon_neptune/models/opencypher_request.py) \| [OpencypherRequestDict](amazon_neptune/models/opencypher_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;[ExecuteOpenCypherQueryOutput](amazon_neptune/models/execute_open_cypher_query_output.py), [ExecuteOpenCypherQueryErrorBody](amazon_neptune/errors/execute_open_cypher_query_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ExecuteOpenCypherQueryOutput](amazon_neptune/models/execute_open_cypher_query_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ExecuteOpenCypherQueryErrorBody](amazon_neptune/errors/execute_open_cypher_query_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_neptune/models/bad_request_exception.py)</code> |
| 408 | <code>[ClientTimeoutException](amazon_neptune/models/client_timeout_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_neptune/models/too_many_requests_exception.py)</code> |
| 500 | <code>[CancelledByMaintenanceException](amazon_neptune/models/cancelled_by_maintenance_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_open_cypher_query_status(query_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetOpenCypherQueryStatusOutput, GetOpenCypherQueryStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the status of a specified openCypher query. When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the neptune-db:GetQueryStatus IAM action in that cluster. Note that the neptune-db:QueryLanguage:OpenCypher IAM condition key can be used in the policy document to restrict the use of openCypher queries (see Condition keys available in Neptune IAM data-access policy statements).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_cypher.with_raw_response.get_open_cypher_query_status("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetOpenCypherQueryStatusOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOpenCypherQueryStatusErrorBody
```

**Async**

```python
result = await async_client.open_cypher.with_raw_response.get_open_cypher_query_status("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetOpenCypherQueryStatusOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOpenCypherQueryStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>query_id</code> | <code>str</code> | The unique ID of the openCypher query for which to retrieve the query status. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;[GetOpenCypherQueryStatusOutput](amazon_neptune/models/get_open_cypher_query_status_output.py), [GetOpenCypherQueryStatusErrorBody](amazon_neptune/errors/get_open_cypher_query_status_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetOpenCypherQueryStatusOutput](amazon_neptune/models/get_open_cypher_query_status_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetOpenCypherQueryStatusErrorBody](amazon_neptune/errors/get_open_cypher_query_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_neptune/models/bad_request_exception.py)</code> |
| 403 | <code>[NeptuneDbAccessDeniedException](amazon_neptune/models/neptune_db_access_denied_exception.py)</code> |
| 408 | <code>[ClientTimeoutException](amazon_neptune/models/client_timeout_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_neptune/models/too_many_requests_exception.py)</code> |
| 500 | <code>[ConcurrentModificationException](amazon_neptune/models/concurrent_modification_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_open_cypher_queries(*, include_waiting: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListOpenCypherQueriesOutput, ListOpenCypherQueriesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists active openCypher queries. See Neptune openCypher status endpoint for more information. When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the neptune-db:GetQueryStatus IAM action in that cluster. Note that the neptune-db:QueryLanguage:OpenCypher IAM condition key can be used in the policy document to restrict the use of openCypher queries (see Condition keys available in Neptune IAM data-access policy statements).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.open_cypher.with_raw_response.list_open_cypher_queries()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListOpenCypherQueriesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListOpenCypherQueriesErrorBody
```

**Async**

```python
result = await async_client.open_cypher.with_raw_response.list_open_cypher_queries()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListOpenCypherQueriesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListOpenCypherQueriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>include_waiting</code> | <code>bool \| None</code> | When set to TRUE and other parameters are not present, causes status information to be returned for waiting queries as well as for running queries.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;[ListOpenCypherQueriesOutput](amazon_neptune/models/list_open_cypher_queries_output.py), [ListOpenCypherQueriesErrorBody](amazon_neptune/errors/list_open_cypher_queries_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListOpenCypherQueriesOutput](amazon_neptune/models/list_open_cypher_queries_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListOpenCypherQueriesErrorBody](amazon_neptune/errors/list_open_cypher_queries_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_neptune/models/bad_request_exception.py)</code> |
| 403 | <code>[NeptuneDbAccessDeniedException](amazon_neptune/models/neptune_db_access_denied_exception.py)</code> |
| 408 | <code>[ClientTimeoutException](amazon_neptune/models/client_timeout_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_neptune/models/too_many_requests_exception.py)</code> |
| 500 | <code>[ConcurrentModificationException](amazon_neptune/models/concurrent_modification_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_neptune/apis/operations.py)

<details>
<summary><code>def add_source_identifier_to_subscription(body: ActionAddSourceIdentifierToSubscriptionRequest | ActionAddSourceIdentifierToSubscriptionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AddSourceIdentifierToSubscriptionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds a source identifier to an existing event notification subscription.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.add_source_identifier_to_subscription(
    ActionAddSourceIdentifierToSubscriptionRequest(
        subscription_name="some example string", source_identifier="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddSourceIdentifierToSubscriptionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.add_source_identifier_to_subscription(
    ActionAddSourceIdentifierToSubscriptionRequest(
        subscription_name="some example string", source_identifier="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddSourceIdentifierToSubscriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionAddSourceIdentifierToSubscriptionRequest](amazon_neptune/models/action_add_source_identifier_to_subscription_request.py) \| [ActionAddSourceIdentifierToSubscriptionRequestDict](amazon_neptune/models/action_add_source_identifier_to_subscription_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [AddSourceIdentifierToSubscriptionErrorBody](amazon_neptune/errors/add_source_identifier_to_subscription_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AddSourceIdentifierToSubscriptionErrorBody](amazon_neptune/errors/add_source_identifier_to_subscription_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def cancel_index_rebuild(rebuild_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CancelIndexRebuildOutput, CancelIndexRebuildErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels an in-progress index rebuild operation. When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the neptune-db:CancelIndexRebuild IAM action in that cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.cancel_index_rebuild("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelIndexRebuildOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelIndexRebuildErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.cancel_index_rebuild("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelIndexRebuildOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelIndexRebuildErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rebuild_id</code> | <code>str</code> | The unique identifier of the index rebuild job to cancel. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;[CancelIndexRebuildOutput](amazon_neptune/models/cancel_index_rebuild_output.py), [CancelIndexRebuildErrorBody](amazon_neptune/errors/cancel_index_rebuild_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CancelIndexRebuildOutput](amazon_neptune/models/cancel_index_rebuild_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CancelIndexRebuildErrorBody](amazon_neptune/errors/cancel_index_rebuild_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ConstraintViolationException](amazon_neptune/models/constraint_violation_exception.py)</code> |
| 403 | <code>[NeptuneDbAccessDeniedException](amazon_neptune/models/neptune_db_access_denied_exception.py)</code> |
| 405 | <code>[MethodNotAllowedException](amazon_neptune/models/method_not_allowed_exception.py)</code> |
| 408 | <code>[ClientTimeoutException](amazon_neptune/models/client_timeout_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_neptune/models/too_many_requests_exception.py)</code> |
| 500 | <code>[CancelledByMaintenanceException](amazon_neptune/models/cancelled_by_maintenance_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def copy_db_cluster_parameter_group(body: ActionCopyDbClusterParameterGroupRequest | ActionCopyDbClusterParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CopyDbClusterParameterGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Copies the specified DB cluster parameter group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.copy_db_cluster_parameter_group(
    ActionCopyDbClusterParameterGroupRequest(
        source_db_cluster_parameter_group_identifier="some example string",
        target_db_cluster_parameter_group_identifier="some example string",
        target_db_cluster_parameter_group_description="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CopyDbClusterParameterGroupErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.copy_db_cluster_parameter_group(
    ActionCopyDbClusterParameterGroupRequest(
        source_db_cluster_parameter_group_identifier="some example string",
        target_db_cluster_parameter_group_identifier="some example string",
        target_db_cluster_parameter_group_description="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CopyDbClusterParameterGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCopyDbClusterParameterGroupRequest](amazon_neptune/models/action_copy_db_cluster_parameter_group_request.py) \| [ActionCopyDbClusterParameterGroupRequestDict](amazon_neptune/models/action_copy_db_cluster_parameter_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [CopyDbClusterParameterGroupErrorBody](amazon_neptune/errors/copy_db_cluster_parameter_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CopyDbClusterParameterGroupErrorBody](amazon_neptune/errors/copy_db_cluster_parameter_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def copy_db_cluster_snapshot(body: ActionCopyDbClusterSnapshotRequest | ActionCopyDbClusterSnapshotRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CopyDbClusterSnapshotErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Copies a snapshot of a DB cluster. To copy a DB cluster snapshot from a shared manual DB cluster snapshot, SourceDBClusterSnapshotIdentifier must be the Amazon Resource Name (ARN) of the shared DB cluster snapshot.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.copy_db_cluster_snapshot(
    ActionCopyDbClusterSnapshotRequest(
        source_db_cluster_snapshot_identifier="some example string",
        target_db_cluster_snapshot_identifier="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CopyDbClusterSnapshotErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.copy_db_cluster_snapshot(
    ActionCopyDbClusterSnapshotRequest(
        source_db_cluster_snapshot_identifier="some example string",
        target_db_cluster_snapshot_identifier="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CopyDbClusterSnapshotErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCopyDbClusterSnapshotRequest](amazon_neptune/models/action_copy_db_cluster_snapshot_request.py) \| [ActionCopyDbClusterSnapshotRequestDict](amazon_neptune/models/action_copy_db_cluster_snapshot_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [CopyDbClusterSnapshotErrorBody](amazon_neptune/errors/copy_db_cluster_snapshot_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CopyDbClusterSnapshotErrorBody](amazon_neptune/errors/copy_db_cluster_snapshot_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def copy_db_parameter_group(body: ActionCopyDbParameterGroupRequest | ActionCopyDbParameterGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CopyDbParameterGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Copies the specified DB parameter group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.copy_db_parameter_group(
    ActionCopyDbParameterGroupRequest(
        source_db_parameter_group_identifier="some example string",
        target_db_parameter_group_identifier="some example string",
        target_db_parameter_group_description="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CopyDbParameterGroupErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.copy_db_parameter_group(
    ActionCopyDbParameterGroupRequest(
        source_db_parameter_group_identifier="some example string",
        target_db_parameter_group_identifier="some example string",
        target_db_parameter_group_description="some example string",
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CopyDbParameterGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionCopyDbParameterGroupRequest](amazon_neptune/models/action_copy_db_parameter_group_request.py) \| [ActionCopyDbParameterGroupRequestDict](amazon_neptune/models/action_copy_db_parameter_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [CopyDbParameterGroupErrorBody](amazon_neptune/errors/copy_db_parameter_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CopyDbParameterGroupErrorBody](amazon_neptune/errors/copy_db_parameter_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_db_subnet_group(body: ActionDeleteDbSubnetGroupRequest | ActionDeleteDbSubnetGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteDbSubnetGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a DB subnet group. The specified database subnet group must not be associated with any DB instances.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_db_subnet_group(
    ActionDeleteDbSubnetGroupRequest(db_subnet_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDbSubnetGroupErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_db_subnet_group(
    ActionDeleteDbSubnetGroupRequest(db_subnet_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDbSubnetGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDeleteDbSubnetGroupRequest](amazon_neptune/models/action_delete_db_subnet_group_request.py) \| [ActionDeleteDbSubnetGroupRequestDict](amazon_neptune/models/action_delete_db_subnet_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [DeleteDbSubnetGroupErrorBody](amazon_neptune/errors/delete_db_subnet_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteDbSubnetGroupErrorBody](amazon_neptune/errors/delete_db_subnet_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_propertygraph_statistics(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeletePropertygraphStatisticsOutput, DeletePropertygraphStatisticsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes statistics for Gremlin and openCypher (property graph) data. When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the neptune-db:DeleteStatistics IAM action in that cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_propertygraph_statistics()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeletePropertygraphStatisticsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePropertygraphStatisticsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_propertygraph_statistics()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeletePropertygraphStatisticsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePropertygraphStatisticsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;[DeletePropertygraphStatisticsOutput](amazon_neptune/models/delete_propertygraph_statistics_output.py), [DeletePropertygraphStatisticsErrorBody](amazon_neptune/errors/delete_propertygraph_statistics_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeletePropertygraphStatisticsOutput](amazon_neptune/models/delete_propertygraph_statistics_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeletePropertygraphStatisticsErrorBody](amazon_neptune/errors/delete_propertygraph_statistics_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_neptune/models/bad_request_exception.py)</code> |
| 403 | <code>[NeptuneDbAccessDeniedException](amazon_neptune/models/neptune_db_access_denied_exception.py)</code> |
| 408 | <code>[ClientTimeoutException](amazon_neptune/models/client_timeout_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_neptune/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_db_cluster_parameters(body: ActionDescribeDbClusterParametersRequest | ActionDescribeDbClusterParametersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDbClusterParametersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the detailed parameter list for a particular DB cluster parameter group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_db_cluster_parameters(
    ActionDescribeDbClusterParametersRequest(db_cluster_parameter_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDbClusterParametersErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_db_cluster_parameters(
    ActionDescribeDbClusterParametersRequest(db_cluster_parameter_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDbClusterParametersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeDbClusterParametersRequest](amazon_neptune/models/action_describe_db_cluster_parameters_request.py) \| [ActionDescribeDbClusterParametersRequestDict](amazon_neptune/models/action_describe_db_cluster_parameters_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [DescribeDbClusterParametersErrorBody](amazon_neptune/errors/describe_db_cluster_parameters_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDbClusterParametersErrorBody](amazon_neptune/errors/describe_db_cluster_parameters_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_db_cluster_snapshot_attributes(body: ActionDescribeDbClusterSnapshotAttributesRequest | ActionDescribeDbClusterSnapshotAttributesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDbClusterSnapshotAttributesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of DB cluster snapshot attribute names and values for a manual DB cluster snapshot. When sharing snapshots with other Amazon accounts, DescribeDBClusterSnapshotAttributes returns the restore attribute and a list of IDs for the Amazon accounts that are authorized to copy or restore the manual DB cluster snapshot. If all is included in the list of values for the restore attribute, then the manual DB cluster snapshot is public and can be copied or restored by all Amazon accounts. To add or remove access for an Amazon account to copy or restore a manual DB cluster snapshot, or to make the manual DB cluster snapshot public or private, use the ModifyDBClusterSnapshotAttribute API action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_db_cluster_snapshot_attributes(
    ActionDescribeDbClusterSnapshotAttributesRequest(db_cluster_snapshot_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDbClusterSnapshotAttributesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_db_cluster_snapshot_attributes(
    ActionDescribeDbClusterSnapshotAttributesRequest(db_cluster_snapshot_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDbClusterSnapshotAttributesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeDbClusterSnapshotAttributesRequest](amazon_neptune/models/action_describe_db_cluster_snapshot_attributes_request.py) \| [ActionDescribeDbClusterSnapshotAttributesRequestDict](amazon_neptune/models/action_describe_db_cluster_snapshot_attributes_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [DescribeDbClusterSnapshotAttributesErrorBody](amazon_neptune/errors/describe_db_cluster_snapshot_attributes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDbClusterSnapshotAttributesErrorBody](amazon_neptune/errors/describe_db_cluster_snapshot_attributes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_db_parameters(body: ActionDescribeDbParametersRequest | ActionDescribeDbParametersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeDbParametersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the detailed parameter list for a particular DB parameter group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_db_parameters(
    ActionDescribeDbParametersRequest(db_parameter_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDbParametersErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_db_parameters(
    ActionDescribeDbParametersRequest(db_parameter_group_name="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDbParametersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeDbParametersRequest](amazon_neptune/models/action_describe_db_parameters_request.py) \| [ActionDescribeDbParametersRequestDict](amazon_neptune/models/action_describe_db_parameters_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [DescribeDbParametersErrorBody](amazon_neptune/errors/describe_db_parameters_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeDbParametersErrorBody](amazon_neptune/errors/describe_db_parameters_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_engine_default_cluster_parameters(body: ActionDescribeEngineDefaultClusterParametersRequest | ActionDescribeEngineDefaultClusterParametersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the default engine and system parameter information for the cluster database engine.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_engine_default_cluster_parameters(
    ActionDescribeEngineDefaultClusterParametersRequest(db_parameter_group_family="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_engine_default_cluster_parameters(
    ActionDescribeEngineDefaultClusterParametersRequest(db_parameter_group_family="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeEngineDefaultClusterParametersRequest](amazon_neptune/models/action_describe_engine_default_cluster_parameters_request.py) \| [ActionDescribeEngineDefaultClusterParametersRequestDict](amazon_neptune/models/action_describe_engine_default_cluster_parameters_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [RawError](amazon_neptune/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_neptune/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_engine_default_parameters(body: ActionDescribeEngineDefaultParametersRequest | ActionDescribeEngineDefaultParametersRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the default engine and system parameter information for the specified database engine.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_engine_default_parameters(
    ActionDescribeEngineDefaultParametersRequest(db_parameter_group_family="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_engine_default_parameters(
    ActionDescribeEngineDefaultParametersRequest(db_parameter_group_family="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeEngineDefaultParametersRequest](amazon_neptune/models/action_describe_engine_default_parameters_request.py) \| [ActionDescribeEngineDefaultParametersRequestDict](amazon_neptune/models/action_describe_engine_default_parameters_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [RawError](amazon_neptune/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_neptune/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_event_categories(body: ActionDescribeEventCategoriesRequest | ActionDescribeEventCategoriesRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Displays a list of categories for all event source types, or, if specified, for a specified source type.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_event_categories(ActionDescribeEventCategoriesRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_event_categories(
    ActionDescribeEventCategoriesRequest()
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeEventCategoriesRequest](amazon_neptune/models/action_describe_event_categories_request.py) \| [ActionDescribeEventCategoriesRequestDict](amazon_neptune/models/action_describe_event_categories_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [RawError](amazon_neptune/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_neptune/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_orderable_db_instance_options(body: ActionDescribeOrderableDbInstanceOptionsRequest | ActionDescribeOrderableDbInstanceOptionsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of orderable DB instance options for the specified engine.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_orderable_db_instance_options(
    ActionDescribeOrderableDbInstanceOptionsRequest(engine="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_orderable_db_instance_options(
    ActionDescribeOrderableDbInstanceOptionsRequest(engine="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeOrderableDbInstanceOptionsRequest](amazon_neptune/models/action_describe_orderable_db_instance_options_request.py) \| [ActionDescribeOrderableDbInstanceOptionsRequestDict](amazon_neptune/models/action_describe_orderable_db_instance_options_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [RawError](amazon_neptune/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](amazon_neptune/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_valid_db_instance_modifications(body: ActionDescribeValidDbInstanceModificationsRequest | ActionDescribeValidDbInstanceModificationsRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeValidDbInstanceModificationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

You can call DescribeValidDBInstanceModifications to learn what modifications you can make to your DB instance. You can use this information when you call ModifyDBInstance.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_valid_db_instance_modifications(
    ActionDescribeValidDbInstanceModificationsRequest(db_instance_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeValidDbInstanceModificationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_valid_db_instance_modifications(
    ActionDescribeValidDbInstanceModificationsRequest(db_instance_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeValidDbInstanceModificationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionDescribeValidDbInstanceModificationsRequest](amazon_neptune/models/action_describe_valid_db_instance_modifications_request.py) \| [ActionDescribeValidDbInstanceModificationsRequestDict](amazon_neptune/models/action_describe_valid_db_instance_modifications_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [DescribeValidDbInstanceModificationsErrorBody](amazon_neptune/errors/describe_valid_db_instance_modifications_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeValidDbInstanceModificationsErrorBody](amazon_neptune/errors/describe_valid_db_instance_modifications_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def execute_fast_reset(*, body: SystemRequest | SystemRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ExecuteFastResetOutput, ExecuteFastResetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The fast reset REST API lets you reset a Neptune graph quicky and easily, removing all of its data. Neptune fast reset is a two-step process. First you call ExecuteFastReset with action set to initiateDatabaseReset. This returns a UUID token which you then include when calling ExecuteFastReset again with action set to performDatabaseReset. See Empty an Amazon Neptune DB cluster using the fast reset API. When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the neptune-db:ResetDatabase IAM action in that cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.execute_fast_reset()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ExecuteFastResetOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExecuteFastResetErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.execute_fast_reset()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ExecuteFastResetOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ExecuteFastResetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SystemRequest](amazon_neptune/models/system_request.py) \| [SystemRequestDict](amazon_neptune/models/system_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;[ExecuteFastResetOutput](amazon_neptune/models/execute_fast_reset_output.py), [ExecuteFastResetErrorBody](amazon_neptune/errors/execute_fast_reset_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ExecuteFastResetOutput](amazon_neptune/models/execute_fast_reset_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ExecuteFastResetErrorBody](amazon_neptune/errors/execute_fast_reset_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ConstraintViolationException](amazon_neptune/models/constraint_violation_exception.py)</code> |
| 403 | <code>[NeptuneDbAccessDeniedException](amazon_neptune/models/neptune_db_access_denied_exception.py)</code> |
| 405 | <code>[MethodNotAllowedException](amazon_neptune/models/method_not_allowed_exception.py)</code> |
| 408 | <code>[ClientTimeoutException](amazon_neptune/models/client_timeout_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_neptune/models/too_many_requests_exception.py)</code> |
| 500 | <code>[ServerShutdownException](amazon_neptune/models/server_shutdown_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def failover_db_cluster(body: ActionFailoverDbClusterRequest | ActionFailoverDbClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, FailoverDbClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Forces a failover for a DB cluster. A failover for a DB cluster promotes one of the Read Replicas (read-only instances) in the DB cluster to be the primary instance (the cluster writer). Amazon Neptune will automatically fail over to a Read Replica, if one exists, when the primary instance fails. You can force a failover when you want to simulate a failure of a primary instance for testing. Because each instance in a DB cluster has its own endpoint address, you will need to clean up and re-establish any existing connections that use those endpoint addresses when the failover is complete.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.failover_db_cluster(ActionFailoverDbClusterRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type FailoverDbClusterErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.failover_db_cluster(ActionFailoverDbClusterRequest())
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type FailoverDbClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionFailoverDbClusterRequest](amazon_neptune/models/action_failover_db_cluster_request.py) \| [ActionFailoverDbClusterRequestDict](amazon_neptune/models/action_failover_db_cluster_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [FailoverDbClusterErrorBody](amazon_neptune/errors/failover_db_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[FailoverDbClusterErrorBody](amazon_neptune/errors/failover_db_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def failover_global_cluster(body: ActionFailoverGlobalClusterRequest | ActionFailoverGlobalClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, FailoverGlobalClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Initiates the failover process for a Neptune global database. A failover for a Neptune global database promotes one of secondary read-only DB clusters to be the primary DB cluster and demotes the primary DB cluster to being a secondary (read-only) DB cluster. In other words, the role of the current primary DB cluster and the selected target secondary DB cluster are switched. The selected secondary DB cluster assumes full read/write capabilities for the Neptune global database. This action applies only to Neptune global databases. This action is only intended for use on healthy Neptune global databases with healthy Neptune DB clusters and no region-wide outages, to test disaster recovery scenarios or to reconfigure the global database topology.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.failover_global_cluster(
    ActionFailoverGlobalClusterRequest(
        global_cluster_identifier="some example string", target_db_cluster_identifier="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type FailoverGlobalClusterErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.failover_global_cluster(
    ActionFailoverGlobalClusterRequest(
        global_cluster_identifier="some example string", target_db_cluster_identifier="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type FailoverGlobalClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionFailoverGlobalClusterRequest](amazon_neptune/models/action_failover_global_cluster_request.py) \| [ActionFailoverGlobalClusterRequestDict](amazon_neptune/models/action_failover_global_cluster_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [FailoverGlobalClusterErrorBody](amazon_neptune/errors/failover_global_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[FailoverGlobalClusterErrorBody](amazon_neptune/errors/failover_global_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_graph_summary(graph_identifier: str, *, mode: ModeOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetGraphSummaryOutput, GetGraphSummaryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a graph summary for a property graph.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_graph_summary("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetGraphSummaryOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGraphSummaryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_graph_summary("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetGraphSummaryOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGraphSummaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>graph_identifier</code> | <code>str</code> | The unique identifier of the Neptune Analytics graph. |
| <code>mode</code> | <code>[ModeOrStr](amazon_neptune/models/enums/mode.py) \| None</code> | The summary mode can take one of two values: basic (the default), and detailed.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;[GetGraphSummaryOutput](amazon_neptune/models/get_graph_summary_output.py), [GetGraphSummaryErrorBody](amazon_neptune/errors/get_graph_summary_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetGraphSummaryOutput](amazon_neptune/models/get_graph_summary_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetGraphSummaryErrorBody](amazon_neptune/errors/get_graph_summary_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationExceptionAmazonNeptuneExporttasksApi](amazon_neptune/models/validation_exception_amazon_neptune_exporttasks_api.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_neptune/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_neptune/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_neptune/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_neptune/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_propertygraph_summary(*, mode: ModeVariantVcfqqeOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetPropertygraphSummaryOutput, GetPropertygraphSummaryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a graph summary for a property graph. When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the neptune-db:GetGraphSummary IAM action in that cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_propertygraph_summary()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPropertygraphSummaryOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPropertygraphSummaryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_propertygraph_summary()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetPropertygraphSummaryOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPropertygraphSummaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>mode</code> | <code>[ModeVariantVcfqqeOrStr](amazon_neptune/models/enums/mode_variant_vcfqqe.py) \| None</code> | Mode can take one of two values: BASIC (the default), and DETAILED.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;[GetPropertygraphSummaryOutput](amazon_neptune/models/get_propertygraph_summary_output.py), [GetPropertygraphSummaryErrorBody](amazon_neptune/errors/get_propertygraph_summary_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetPropertygraphSummaryOutput](amazon_neptune/models/get_propertygraph_summary_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetPropertygraphSummaryErrorBody](amazon_neptune/errors/get_propertygraph_summary_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_neptune/models/bad_request_exception.py)</code> |
| 403 | <code>[NeptuneDbAccessDeniedException](amazon_neptune/models/neptune_db_access_denied_exception.py)</code> |
| 408 | <code>[ClientTimeoutException](amazon_neptune/models/client_timeout_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_neptune/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_rdf_graph_summary(*, mode: ModeVariantVcfqqeOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetRdfGraphSummaryOutput, GetRdfGraphSummaryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a graph summary for an RDF graph. When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the neptune-db:GetGraphSummary IAM action in that cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_rdf_graph_summary()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRdfGraphSummaryOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRdfGraphSummaryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_rdf_graph_summary()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRdfGraphSummaryOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRdfGraphSummaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>mode</code> | <code>[ModeVariantVcfqqeOrStr](amazon_neptune/models/enums/mode_variant_vcfqqe.py) \| None</code> | Mode can take one of two values: BASIC (the default), and DETAILED.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;[GetRdfGraphSummaryOutput](amazon_neptune/models/get_rdf_graph_summary_output.py), [GetRdfGraphSummaryErrorBody](amazon_neptune/errors/get_rdf_graph_summary_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetRdfGraphSummaryOutput](amazon_neptune/models/get_rdf_graph_summary_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetRdfGraphSummaryErrorBody](amazon_neptune/errors/get_rdf_graph_summary_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_neptune/models/bad_request_exception.py)</code> |
| 403 | <code>[NeptuneDbAccessDeniedException](amazon_neptune/models/neptune_db_access_denied_exception.py)</code> |
| 408 | <code>[ClientTimeoutException](amazon_neptune/models/client_timeout_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_neptune/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_db_cluster_snapshot_attribute(body: ActionModifyDbClusterSnapshotAttributeRequest | ActionModifyDbClusterSnapshotAttributeRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyDbClusterSnapshotAttributeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds an attribute and values to, or removes an attribute and values from, a manual DB cluster snapshot. To share a manual DB cluster snapshot with other Amazon accounts, specify restore as the AttributeName and use the ValuesToAdd parameter to add a list of IDs of the Amazon accounts that are authorized to restore the manual DB cluster snapshot. Use the value all to make the manual DB cluster snapshot public, which means that it can be copied or restored by all Amazon accounts. Do not add the all value for any manual DB cluster snapshots that contain private information that you don't want available to all Amazon accounts. If a manual DB cluster snapshot is encrypted, it can be shared, but only by specifying a list of authorized Amazon account IDs for the ValuesToAdd parameter. You can't use all as a value for that parameter in this case. To view which Amazon accounts have access to copy or restore a manual DB cluster snapshot, or whether a manual DB cluster snapshot public or private, use the DescribeDBClusterSnapshotAttributes API action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.modify_db_cluster_snapshot_attribute(
    ActionModifyDbClusterSnapshotAttributeRequest(
        db_cluster_snapshot_identifier="some example string", attribute_name="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyDbClusterSnapshotAttributeErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.modify_db_cluster_snapshot_attribute(
    ActionModifyDbClusterSnapshotAttributeRequest(
        db_cluster_snapshot_identifier="some example string", attribute_name="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyDbClusterSnapshotAttributeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyDbClusterSnapshotAttributeRequest](amazon_neptune/models/action_modify_db_cluster_snapshot_attribute_request.py) \| [ActionModifyDbClusterSnapshotAttributeRequestDict](amazon_neptune/models/action_modify_db_cluster_snapshot_attribute_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [ModifyDbClusterSnapshotAttributeErrorBody](amazon_neptune/errors/modify_db_cluster_snapshot_attribute_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyDbClusterSnapshotAttributeErrorBody](amazon_neptune/errors/modify_db_cluster_snapshot_attribute_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_db_subnet_group(body: ActionModifyDbSubnetGroupRequest | ActionModifyDbSubnetGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ModifyDbSubnetGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies an existing DB subnet group. DB subnet groups must contain at least one subnet in at least two AZs in the Amazon Region.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.modify_db_subnet_group(
    ActionModifyDbSubnetGroupRequest(db_subnet_group_name="some example string", subnet_ids=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyDbSubnetGroupErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.modify_db_subnet_group(
    ActionModifyDbSubnetGroupRequest(db_subnet_group_name="some example string", subnet_ids=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ModifyDbSubnetGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionModifyDbSubnetGroupRequest](amazon_neptune/models/action_modify_db_subnet_group_request.py) \| [ActionModifyDbSubnetGroupRequestDict](amazon_neptune/models/action_modify_db_subnet_group_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [ModifyDbSubnetGroupErrorBody](amazon_neptune/errors/modify_db_subnet_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ModifyDbSubnetGroupErrorBody](amazon_neptune/errors/modify_db_subnet_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def promote_read_replica_db_cluster(body: ActionPromoteReadReplicaDbClusterRequest | ActionPromoteReadReplicaDbClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, PromoteReadReplicaDbClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Not supported.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.promote_read_replica_db_cluster(
    ActionPromoteReadReplicaDbClusterRequest(db_cluster_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PromoteReadReplicaDbClusterErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.promote_read_replica_db_cluster(
    ActionPromoteReadReplicaDbClusterRequest(db_cluster_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PromoteReadReplicaDbClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionPromoteReadReplicaDbClusterRequest](amazon_neptune/models/action_promote_read_replica_db_cluster_request.py) \| [ActionPromoteReadReplicaDbClusterRequestDict](amazon_neptune/models/action_promote_read_replica_db_cluster_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [PromoteReadReplicaDbClusterErrorBody](amazon_neptune/errors/promote_read_replica_db_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[PromoteReadReplicaDbClusterErrorBody](amazon_neptune/errors/promote_read_replica_db_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reboot_db_instance(body: ActionRebootDbInstanceRequest | ActionRebootDbInstanceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RebootDbInstanceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

You might need to reboot your DB instance, usually for maintenance reasons. For example, if you make certain modifications, or if you change the DB parameter group associated with the DB instance, you must reboot the instance for the changes to take effect. Rebooting a DB instance restarts the database engine service. Rebooting a DB instance results in a momentary outage, during which the DB instance status is set to rebooting.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.reboot_db_instance(
    ActionRebootDbInstanceRequest(db_instance_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RebootDbInstanceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.reboot_db_instance(
    ActionRebootDbInstanceRequest(db_instance_identifier="some example string")
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RebootDbInstanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionRebootDbInstanceRequest](amazon_neptune/models/action_reboot_db_instance_request.py) \| [ActionRebootDbInstanceRequestDict](amazon_neptune/models/action_reboot_db_instance_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [RebootDbInstanceErrorBody](amazon_neptune/errors/reboot_db_instance_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RebootDbInstanceErrorBody](amazon_neptune/errors/reboot_db_instance_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_from_global_cluster(body: ActionRemoveFromGlobalClusterRequest | ActionRemoveFromGlobalClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RemoveFromGlobalClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Detaches a Neptune DB cluster from a Neptune global database. A secondary cluster becomes a normal standalone cluster with read-write capability instead of being read-only, and no longer receives data from the primary cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.remove_from_global_cluster(
    ActionRemoveFromGlobalClusterRequest(
        global_cluster_identifier="some example string", db_cluster_identifier="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveFromGlobalClusterErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.remove_from_global_cluster(
    ActionRemoveFromGlobalClusterRequest(
        global_cluster_identifier="some example string", db_cluster_identifier="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveFromGlobalClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionRemoveFromGlobalClusterRequest](amazon_neptune/models/action_remove_from_global_cluster_request.py) \| [ActionRemoveFromGlobalClusterRequestDict](amazon_neptune/models/action_remove_from_global_cluster_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [RemoveFromGlobalClusterErrorBody](amazon_neptune/errors/remove_from_global_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RemoveFromGlobalClusterErrorBody](amazon_neptune/errors/remove_from_global_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_source_identifier_from_subscription(body: ActionRemoveSourceIdentifierFromSubscriptionRequest | ActionRemoveSourceIdentifierFromSubscriptionRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RemoveSourceIdentifierFromSubscriptionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes a source identifier from an existing event notification subscription.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.remove_source_identifier_from_subscription(
    ActionRemoveSourceIdentifierFromSubscriptionRequest(
        subscription_name="some example string", source_identifier="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveSourceIdentifierFromSubscriptionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.remove_source_identifier_from_subscription(
    ActionRemoveSourceIdentifierFromSubscriptionRequest(
        subscription_name="some example string", source_identifier="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveSourceIdentifierFromSubscriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionRemoveSourceIdentifierFromSubscriptionRequest](amazon_neptune/models/action_remove_source_identifier_from_subscription_request.py) \| [ActionRemoveSourceIdentifierFromSubscriptionRequestDict](amazon_neptune/models/action_remove_source_identifier_from_subscription_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [RemoveSourceIdentifierFromSubscriptionErrorBody](amazon_neptune/errors/remove_source_identifier_from_subscription_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RemoveSourceIdentifierFromSubscriptionErrorBody](amazon_neptune/errors/remove_source_identifier_from_subscription_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_tags_from_resource(body: ActionRemoveTagsFromResourceRequest | ActionRemoveTagsFromResourceRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RemoveTagsFromResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes metadata tags from an Amazon Neptune resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.remove_tags_from_resource(
    ActionRemoveTagsFromResourceRequest(resource_name="some example string", tag_keys=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveTagsFromResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.remove_tags_from_resource(
    ActionRemoveTagsFromResourceRequest(resource_name="some example string", tag_keys=["some example string"])
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveTagsFromResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionRemoveTagsFromResourceRequest](amazon_neptune/models/action_remove_tags_from_resource_request.py) \| [ActionRemoveTagsFromResourceRequestDict](amazon_neptune/models/action_remove_tags_from_resource_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [RemoveTagsFromResourceErrorBody](amazon_neptune/errors/remove_tags_from_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RemoveTagsFromResourceErrorBody](amazon_neptune/errors/remove_tags_from_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_graph(graph_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartGraphOutput, StartGraphErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts the specific graph.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_graph("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartGraphOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartGraphErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_graph("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartGraphOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartGraphErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>graph_identifier</code> | <code>str</code> | The unique identifier of the Neptune Analytics graph. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;[StartGraphOutput](amazon_neptune/models/start_graph_output.py), [StartGraphErrorBody](amazon_neptune/errors/start_graph_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartGraphOutput](amazon_neptune/models/start_graph_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartGraphErrorBody](amazon_neptune/errors/start_graph_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationExceptionAmazonNeptuneExporttasksApi](amazon_neptune/models/validation_exception_amazon_neptune_exporttasks_api.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_neptune/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_neptune/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_neptune/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_neptune/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_graph(graph_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StopGraphOutput, StopGraphErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops the specific graph.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.stop_graph("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopGraphOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopGraphErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.stop_graph("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopGraphOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopGraphErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>graph_identifier</code> | <code>str</code> | The unique identifier of the Neptune Analytics graph. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;[StopGraphOutput](amazon_neptune/models/stop_graph_output.py), [StopGraphErrorBody](amazon_neptune/errors/stop_graph_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StopGraphOutput](amazon_neptune/models/stop_graph_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[StopGraphErrorBody](amazon_neptune/errors/stop_graph_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationExceptionAmazonNeptuneExporttasksApi](amazon_neptune/models/validation_exception_amazon_neptune_exporttasks_api.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_neptune/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_neptune/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_neptune/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_neptune/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def switchover_global_cluster(body: ActionSwitchoverGlobalClusterRequest | ActionSwitchoverGlobalClusterRequestDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SwitchoverGlobalClusterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Switches over the specified secondary DB cluster to be the new primary DB cluster in the global database cluster. Switchover operations were previously called "managed planned failovers." Promotes the specified secondary cluster to assume full read/write capabilities and demotes the current primary cluster to a secondary (read-only) cluster, maintaining the original replication topology. All secondary clusters are synchronized with the primary at the beginning of the process so the new primary continues operations for the global database without losing any data. Your database is unavailable for a short time while the primary and selected secondary clusters are assuming their new roles. This operation is intended for controlled environments, for operations such as "regional rotation" or to fall back to the original primary after a global database failover.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.switchover_global_cluster(
    ActionSwitchoverGlobalClusterRequest(
        global_cluster_identifier="some example string", target_db_cluster_identifier="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SwitchoverGlobalClusterErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.switchover_global_cluster(
    ActionSwitchoverGlobalClusterRequest(
        global_cluster_identifier="some example string", target_db_cluster_identifier="some example string"
    ),
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SwitchoverGlobalClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ActionSwitchoverGlobalClusterRequest](amazon_neptune/models/action_switchover_global_cluster_request.py) \| [ActionSwitchoverGlobalClusterRequestDict](amazon_neptune/models/action_switchover_global_cluster_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;None, [SwitchoverGlobalClusterErrorBody](amazon_neptune/errors/switchover_global_cluster_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SwitchoverGlobalClusterErrorBody](amazon_neptune/errors/switchover_global_cluster_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404 | <code>[RawError](amazon_neptune/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds tags to the specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | ARN of the resource for which tags need to be added. |
| <code>body</code> | <code>[TagsRequest](amazon_neptune/models/tags_request.py) \| [TagsRequestDict](amazon_neptune/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceErrorBody](amazon_neptune/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_neptune/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationExceptionAmazonNeptuneExporttasksApi](amazon_neptune/models/validation_exception_amazon_neptune_exporttasks_api.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_neptune/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_neptune/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_neptune/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the specified tags from the specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | ARN of the resource whose tag needs to be removed. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | Tag keys for the tags to be removed. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceErrorBody](amazon_neptune/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_neptune/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationExceptionAmazonNeptuneExporttasksApi](amazon_neptune/models/validation_exception_amazon_neptune_exporttasks_api.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_neptune/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_neptune/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_neptune/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Storage

> Source: [Storage](amazon_neptune/apis/storage.py)

<details>
<summary><code>def get_index_rebuild_status(rebuild_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetIndexRebuildStatusOutput, GetIndexRebuildStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the status of an index rebuild operation. When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the neptune-db:GetIndexRebuildStatus IAM action in that cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.storage.with_raw_response.get_index_rebuild_status("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIndexRebuildStatusOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIndexRebuildStatusErrorBody
```

**Async**

```python
result = await async_client.storage.with_raw_response.get_index_rebuild_status("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIndexRebuildStatusOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIndexRebuildStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>rebuild_id</code> | <code>str</code> | The unique identifier of the index rebuild job returned by the StartIndexRebuild operation. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;[GetIndexRebuildStatusOutput](amazon_neptune/models/get_index_rebuild_status_output.py), [GetIndexRebuildStatusErrorBody](amazon_neptune/errors/get_index_rebuild_status_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetIndexRebuildStatusOutput](amazon_neptune/models/get_index_rebuild_status_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetIndexRebuildStatusErrorBody](amazon_neptune/errors/get_index_rebuild_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ConstraintViolationException](amazon_neptune/models/constraint_violation_exception.py)</code> |
| 403 | <code>[NeptuneDbAccessDeniedException](amazon_neptune/models/neptune_db_access_denied_exception.py)</code> |
| 405 | <code>[MethodNotAllowedException](amazon_neptune/models/method_not_allowed_exception.py)</code> |
| 408 | <code>[ClientTimeoutException](amazon_neptune/models/client_timeout_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_neptune/models/too_many_requests_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_neptune/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_storage_info(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetStorageOutput, GetStorageInfoErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves storage information for the Neptune database instance, including approximate total storage used and per-category size and entry counts. Storage categories include: Quad indexes - the indexes that store graph data, for both RDF (SPARQL) and Property Graph (Gremlin/openCypher) models. Dictionaries - the term dictionaries, including total dictionary storage and the portion used by blob (large value) entries. Undo logs - the undo logs, reported as a total size and the number of entries in the undo log list. Streams - the change-log streams. Schema - the schema. DFE statistics - the DFE engine statistics. System metadata - internal system metadata. When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the neptune-db:GetStorageInfo IAM action in that cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.storage.with_raw_response.get_storage_info()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetStorageOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStorageInfoErrorBody
```

**Async**

```python
result = await async_client.storage.with_raw_response.get_storage_info()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetStorageOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetStorageInfoErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;[GetStorageOutput](amazon_neptune/models/get_storage_output.py), [GetStorageInfoErrorBody](amazon_neptune/errors/get_storage_info_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetStorageOutput](amazon_neptune/models/get_storage_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetStorageInfoErrorBody](amazon_neptune/errors/get_storage_info_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ConstraintViolationException](amazon_neptune/models/constraint_violation_exception.py)</code> |
| 403 | <code>[NeptuneDbAccessDeniedException](amazon_neptune/models/neptune_db_access_denied_exception.py)</code> |
| 405 | <code>[MethodNotAllowedException](amazon_neptune/models/method_not_allowed_exception.py)</code> |
| 408 | <code>[ClientTimeoutException](amazon_neptune/models/client_timeout_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_neptune/models/too_many_requests_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_neptune/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_index_rebuilds(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListIndexRebuildsOutput, ListIndexRebuildsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of all index rebuild operation identifiers. When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the neptune-db:ListIndexRebuilds IAM action in that cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.storage.with_raw_response.list_index_rebuilds()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListIndexRebuildsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIndexRebuildsErrorBody
```

**Async**

```python
result = await async_client.storage.with_raw_response.list_index_rebuilds()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListIndexRebuildsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIndexRebuildsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;[ListIndexRebuildsOutput](amazon_neptune/models/list_index_rebuilds_output.py), [ListIndexRebuildsErrorBody](amazon_neptune/errors/list_index_rebuilds_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListIndexRebuildsOutput](amazon_neptune/models/list_index_rebuilds_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListIndexRebuildsErrorBody](amazon_neptune/errors/list_index_rebuilds_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ConstraintViolationException](amazon_neptune/models/constraint_violation_exception.py)</code> |
| 403 | <code>[NeptuneDbAccessDeniedException](amazon_neptune/models/neptune_db_access_denied_exception.py)</code> |
| 405 | <code>[MethodNotAllowedException](amazon_neptune/models/method_not_allowed_exception.py)</code> |
| 408 | <code>[ClientTimeoutException](amazon_neptune/models/client_timeout_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_neptune/models/too_many_requests_exception.py)</code> |
| 500 | <code>[InternalFailureException](amazon_neptune/models/internal_failure_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_index_rebuild(*, scope: ScopeStartIndexRebuildOrStr | None = None, concurrency: int | None = None, write_buffer_size: WriteBufferSizeStartIndexRebuildOrStr | None = None, body: StorageIndexesRebuildsRequest | StorageIndexesRebuildsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartIndexRebuildOutput, StartIndexRebuildErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Initiates an index rebuild operation to optimize storage and improve query performance. The rebuild operation reorganizes index to reclaim space and improve efficiency. When invoking this operation in a Neptune cluster that has IAM authentication enabled, the IAM user or role making the request must have a policy attached that allows the neptune-db:StartIndexRebuild IAM action in that cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.storage.with_raw_response.start_index_rebuild()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartIndexRebuildOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartIndexRebuildErrorBody
```

**Async**

```python
result = await async_client.storage.with_raw_response.start_index_rebuild()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartIndexRebuildOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartIndexRebuildErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>scope</code> | <code>[ScopeStartIndexRebuildOrStr](amazon_neptune/models/enums/scope_start_index_rebuild.py) \| None</code> | Specifies the scope of the rebuild operation. Possible values are: ALL - Rebuild all (quads and dictionaries). This is the default if not specified. QUADS - Rebuild only the quad indexes. DICTIONARIES - Rebuild only the dictionaries.<br>**Default**: <code>None</code> |
| <code>concurrency</code> | <code>int \| None</code> | The number of concurrent indexes to rebuild in parallel. If not specified, defaults to 1. Valid values are between 1 and the number of vCPUs available on the writer instance. If the value exceeds the available vCPUs, it is capped at the maximum instead of returning an InvalidParameterException. The effective (capped) value is returned in the response. Higher concurrency can shorten the overall rebuild, but also increases CPU and I/O load during the operation.<br>**Default**: <code>None</code> |
| <code>write_buffer_size</code> | <code>[WriteBufferSizeStartIndexRebuildOrStr](amazon_neptune/models/enums/write_buffer_size_start_index_rebuild.py) \| None</code> | Controls the buffer size used for tracking concurrent write operations during the index rebuild. If your database has high write traffic during the rebuild, a larger buffer prevents the operation from failing due to buffer overflow. Possible values are: LOW - Suitable for databases with light to moderate write activity. This is the default. MEDIUM - Recommended for databases with sustained write traffic or bulk loading. HIGH - Use when rebuilding indexes during heavy write workloads or continuous bulk data ingestion. If your rebuild fails and you are actively writing data to the database, retr<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[StorageIndexesRebuildsRequest](amazon_neptune/models/storage_indexes_rebuilds_request.py) \| [StorageIndexesRebuildsRequestDict](amazon_neptune/models/storage_indexes_rebuilds_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_neptune/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_neptune/core/results.py)&#91;[StartIndexRebuildOutput](amazon_neptune/models/start_index_rebuild_output.py), [StartIndexRebuildErrorBody](amazon_neptune/errors/start_index_rebuild_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartIndexRebuildOutput](amazon_neptune/models/start_index_rebuild_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartIndexRebuildErrorBody](amazon_neptune/errors/start_index_rebuild_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ConstraintViolationException](amazon_neptune/models/constraint_violation_exception.py)</code> |
| 403 | <code>[NeptuneDbAccessDeniedException](amazon_neptune/models/neptune_db_access_denied_exception.py)</code> |
| 404 | <code>[NeptuneDbResourceNotFoundException](amazon_neptune/models/neptune_db_resource_not_found_exception.py)</code> |
| 405 | <code>[MethodNotAllowedException](amazon_neptune/models/method_not_allowed_exception.py)</code> |
| 408 | <code>[ClientTimeoutException](amazon_neptune/models/client_timeout_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_neptune/models/too_many_requests_exception.py)</code> |
| 500 | <code>[ConcurrentModificationException](amazon_neptune/models/concurrent_modification_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_neptune/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

