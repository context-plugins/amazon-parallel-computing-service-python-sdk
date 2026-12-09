# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonParallelComputingServiceClient](amazon_parallel_computing_service/client.py)

## Createcluster

> Source: [Createcluster](amazon_parallel_computing_service/apis/createcluster.py)

<details>
<summary><code>def create_cluster(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a cluster in your account. PCS creates the cluster controller in a service-owned account. The cluster controller communicates with the cluster resources in your account. The subnets and security groups for the cluster must already exist before you use this API action. It takes time for PCS to create the cluster. The cluster is in a Creating state until it is ready to use. There can only be 1 cluster in a Creating state per Amazon Web Services Region per Amazon Web Services account. CreateCluster fails with a ServiceQuotaExceededException if there is already a cluster in a Creating state.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.createcluster.create_cluster(XAmzTarget.AWS_PARALLEL_COMPUTING_SERVICE_CREATE_CLUSTER)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateClusterErrorBody
```

**Async**

```python
try:
    await async_client.createcluster.create_cluster(XAmzTarget.AWS_PARALLEL_COMPUTING_SERVICE_CREATE_CLUSTER)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_parallel_computing_service/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_parallel_computing_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_parallel_computing_service/core/exceptions.py)&#91;[CreateClusterErrorBody](amazon_parallel_computing_service/errors/create_cluster_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 409, 429, 500 | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Createcomputenodegroup

> Source: [Createcomputenodegroup](amazon_parallel_computing_service/apis/createcomputenodegroup.py)

<details>
<summary><code>def create_compute_node_group(x_amz_target: XAmzTargetAwsParallelComputingServiceCreatecomputenodegroupApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a managed set of compute nodes. You associate a compute node group with a cluster through 1 or more PCS queues or as part of the login fleet. A compute node group includes the definition of the compute properties and lifecycle management. PCS uses the information you provide to this API action to launch compute nodes in your account. You can only specify subnets in the same Amazon VPC as your cluster. You receive billing charges for the compute nodes that PCS launches in your account. You can configure common instance settings, such as the AMI, security groups, and SSH key pair, directly on the compute node group, or you can provide a custom EC2 launch template. To use a launch template that PCS manages, set launchTemplateMode to MANAGED and don't provide customLaunchTemplate. In this case, you must specify amiId and securityGroupIds. For more information, see Configuring instance settings for compute node groups in PCS in the PCS User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.createcomputenodegroup.create_compute_node_group(
        XAmzTargetAwsParallelComputingServiceCreatecomputenodegroupApi.AWS_PARALLEL_COMPUTING_SERVICE_CREATE_COMPUTE_NODE_GROUP,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateComputeNodeGroupErrorBody
```

**Async**

```python
try:
    await async_client.createcomputenodegroup.create_compute_node_group(
        XAmzTargetAwsParallelComputingServiceCreatecomputenodegroupApi.AWS_PARALLEL_COMPUTING_SERVICE_CREATE_COMPUTE_NODE_GROUP,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateComputeNodeGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsParallelComputingServiceCreatecomputenodegroupApiOrStr](amazon_parallel_computing_service/models/enums/x_amz_target_aws_parallel_computing_service_createcomputenodegroup_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_parallel_computing_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_parallel_computing_service/core/exceptions.py)&#91;[CreateComputeNodeGroupErrorBody](amazon_parallel_computing_service/errors/create_compute_node_group_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Createqueue

> Source: [Createqueue](amazon_parallel_computing_service/apis/createqueue.py)

<details>
<summary><code>def create_queue(x_amz_target: XAmzTargetAwsParallelComputingServiceCreatequeueApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a job queue. You must associate 1 or more compute node groups with the queue. You can associate 1 compute node group with multiple queues.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.createqueue.create_queue(
        XAmzTargetAwsParallelComputingServiceCreatequeueApi.AWS_PARALLEL_COMPUTING_SERVICE_CREATE_QUEUE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateQueueErrorBody
```

**Async**

```python
try:
    await async_client.createqueue.create_queue(
        XAmzTargetAwsParallelComputingServiceCreatequeueApi.AWS_PARALLEL_COMPUTING_SERVICE_CREATE_QUEUE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateQueueErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsParallelComputingServiceCreatequeueApiOrStr](amazon_parallel_computing_service/models/enums/x_amz_target_aws_parallel_computing_service_createqueue_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_parallel_computing_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_parallel_computing_service/core/exceptions.py)&#91;[CreateQueueErrorBody](amazon_parallel_computing_service/errors/create_queue_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Deletecluster

> Source: [Deletecluster](amazon_parallel_computing_service/apis/deletecluster.py)

<details>
<summary><code>def delete_cluster(x_amz_target: XAmzTargetAwsParallelComputingServiceDeleteclusterApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a cluster and all its linked resources. You must delete all queues and compute node groups associated with the cluster before you can delete the cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.deletecluster.delete_cluster(
        XAmzTargetAwsParallelComputingServiceDeleteclusterApi.AWS_PARALLEL_COMPUTING_SERVICE_DELETE_CLUSTER
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteClusterErrorBody
```

**Async**

```python
try:
    await async_client.deletecluster.delete_cluster(
        XAmzTargetAwsParallelComputingServiceDeleteclusterApi.AWS_PARALLEL_COMPUTING_SERVICE_DELETE_CLUSTER
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsParallelComputingServiceDeleteclusterApiOrStr](amazon_parallel_computing_service/models/enums/x_amz_target_aws_parallel_computing_service_deletecluster_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_parallel_computing_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_parallel_computing_service/core/exceptions.py)&#91;[DeleteClusterErrorBody](amazon_parallel_computing_service/errors/delete_cluster_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Deletecomputenodegroup

> Source: [Deletecomputenodegroup](amazon_parallel_computing_service/apis/deletecomputenodegroup.py)

<details>
<summary><code>def delete_compute_node_group(x_amz_target: XAmzTargetAwsParallelComputingServiceDeletecomputenodegroupApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a compute node group. You must delete all queues associated with the compute node group first.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.deletecomputenodegroup.delete_compute_node_group(
        XAmzTargetAwsParallelComputingServiceDeletecomputenodegroupApi.AWS_PARALLEL_COMPUTING_SERVICE_DELETE_COMPUTE_NODE_GROUP,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteComputeNodeGroupErrorBody
```

**Async**

```python
try:
    await async_client.deletecomputenodegroup.delete_compute_node_group(
        XAmzTargetAwsParallelComputingServiceDeletecomputenodegroupApi.AWS_PARALLEL_COMPUTING_SERVICE_DELETE_COMPUTE_NODE_GROUP,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteComputeNodeGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsParallelComputingServiceDeletecomputenodegroupApiOrStr](amazon_parallel_computing_service/models/enums/x_amz_target_aws_parallel_computing_service_deletecomputenodegroup_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_parallel_computing_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_parallel_computing_service/core/exceptions.py)&#91;[DeleteComputeNodeGroupErrorBody](amazon_parallel_computing_service/errors/delete_compute_node_group_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Deletequeue

> Source: [Deletequeue](amazon_parallel_computing_service/apis/deletequeue.py)

<details>
<summary><code>def delete_queue(x_amz_target: XAmzTargetAwsParallelComputingServiceDeletequeueApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a job queue. If the compute node group associated with this queue isn't associated with any other queues, PCS terminates all the compute nodes for this queue.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.deletequeue.delete_queue(
        XAmzTargetAwsParallelComputingServiceDeletequeueApi.AWS_PARALLEL_COMPUTING_SERVICE_DELETE_QUEUE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteQueueErrorBody
```

**Async**

```python
try:
    await async_client.deletequeue.delete_queue(
        XAmzTargetAwsParallelComputingServiceDeletequeueApi.AWS_PARALLEL_COMPUTING_SERVICE_DELETE_QUEUE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteQueueErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsParallelComputingServiceDeletequeueApiOrStr](amazon_parallel_computing_service/models/enums/x_amz_target_aws_parallel_computing_service_deletequeue_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_parallel_computing_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_parallel_computing_service/core/exceptions.py)&#91;[DeleteQueueErrorBody](amazon_parallel_computing_service/errors/delete_queue_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Getcluster

> Source: [Getcluster](amazon_parallel_computing_service/apis/getcluster.py)

<details>
<summary><code>def get_cluster(x_amz_target: XAmzTargetAwsParallelComputingServiceGetclusterApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns detailed information about a running cluster in your account. This API action provides networking information, endpoint information for communication with the scheduler, and provisioning status.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.getcluster.get_cluster(
        XAmzTargetAwsParallelComputingServiceGetclusterApi.AWS_PARALLEL_COMPUTING_SERVICE_GET_CLUSTER
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetClusterErrorBody
```

**Async**

```python
try:
    await async_client.getcluster.get_cluster(
        XAmzTargetAwsParallelComputingServiceGetclusterApi.AWS_PARALLEL_COMPUTING_SERVICE_GET_CLUSTER
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsParallelComputingServiceGetclusterApiOrStr](amazon_parallel_computing_service/models/enums/x_amz_target_aws_parallel_computing_service_getcluster_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_parallel_computing_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_parallel_computing_service/core/exceptions.py)&#91;[GetClusterErrorBody](amazon_parallel_computing_service/errors/get_cluster_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Getcomputenodegroup

> Source: [Getcomputenodegroup](amazon_parallel_computing_service/apis/getcomputenodegroup.py)

<details>
<summary><code>def get_compute_node_group(x_amz_target: XAmzTargetAwsParallelComputingServiceGetcomputenodegroupApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns detailed information about a compute node group. This API action provides networking information, EC2 instance type, compute node group status, and scheduler (such as Slurm) configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.getcomputenodegroup.get_compute_node_group(
        XAmzTargetAwsParallelComputingServiceGetcomputenodegroupApi.AWS_PARALLEL_COMPUTING_SERVICE_GET_COMPUTE_NODE_GROUP,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetComputeNodeGroupErrorBody
```

**Async**

```python
try:
    await async_client.getcomputenodegroup.get_compute_node_group(
        XAmzTargetAwsParallelComputingServiceGetcomputenodegroupApi.AWS_PARALLEL_COMPUTING_SERVICE_GET_COMPUTE_NODE_GROUP,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetComputeNodeGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsParallelComputingServiceGetcomputenodegroupApiOrStr](amazon_parallel_computing_service/models/enums/x_amz_target_aws_parallel_computing_service_getcomputenodegroup_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_parallel_computing_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_parallel_computing_service/core/exceptions.py)&#91;[GetComputeNodeGroupErrorBody](amazon_parallel_computing_service/errors/get_compute_node_group_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Getqueue

> Source: [Getqueue](amazon_parallel_computing_service/apis/getqueue.py)

<details>
<summary><code>def get_queue(x_amz_target: XAmzTargetAwsParallelComputingServiceGetqueueApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns detailed information about a queue. The information includes the compute node groups that the queue uses to schedule jobs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.getqueue.get_queue(XAmzTargetAwsParallelComputingServiceGetqueueApi.AWS_PARALLEL_COMPUTING_SERVICE_GET_QUEUE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetQueueErrorBody
```

**Async**

```python
try:
    await async_client.getqueue.get_queue(
        XAmzTargetAwsParallelComputingServiceGetqueueApi.AWS_PARALLEL_COMPUTING_SERVICE_GET_QUEUE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetQueueErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsParallelComputingServiceGetqueueApiOrStr](amazon_parallel_computing_service/models/enums/x_amz_target_aws_parallel_computing_service_getqueue_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_parallel_computing_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_parallel_computing_service/core/exceptions.py)&#91;[GetQueueErrorBody](amazon_parallel_computing_service/errors/get_queue_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ListTagsForResource

> Source: [ListTagsForResource](amazon_parallel_computing_service/apis/list_tags_for_resource.py)

<details>
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetAwsParallelComputingServiceListTagsForResourceApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all tags on an PCS resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.list_tags_for_resource.list_tags_for_resource(
        XAmzTargetAwsParallelComputingServiceListTagsForResourceApi.AWS_PARALLEL_COMPUTING_SERVICE_LIST_TAGS_FOR_RESOURCE,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    await async_client.list_tags_for_resource.list_tags_for_resource(
        XAmzTargetAwsParallelComputingServiceListTagsForResourceApi.AWS_PARALLEL_COMPUTING_SERVICE_LIST_TAGS_FOR_RESOURCE,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsParallelComputingServiceListTagsForResourceApiOrStr](amazon_parallel_computing_service/models/enums/x_amz_target_aws_parallel_computing_service_list_tags_for_resource_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_parallel_computing_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_parallel_computing_service/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_parallel_computing_service/errors/list_tags_for_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Listclusters

> Source: [Listclusters](amazon_parallel_computing_service/apis/listclusters.py)

<details>
<summary><code>def list_clusters(x_amz_target: XAmzTargetAwsParallelComputingServiceListclustersApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of running clusters in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.listclusters.list_clusters(
        XAmzTargetAwsParallelComputingServiceListclustersApi.AWS_PARALLEL_COMPUTING_SERVICE_LIST_CLUSTERS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListClustersErrorBody
```

**Async**

```python
try:
    await async_client.listclusters.list_clusters(
        XAmzTargetAwsParallelComputingServiceListclustersApi.AWS_PARALLEL_COMPUTING_SERVICE_LIST_CLUSTERS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListClustersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsParallelComputingServiceListclustersApiOrStr](amazon_parallel_computing_service/models/enums/x_amz_target_aws_parallel_computing_service_listclusters_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_parallel_computing_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_parallel_computing_service/core/exceptions.py)&#91;[ListClustersErrorBody](amazon_parallel_computing_service/errors/list_clusters_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Listcomputenodegroups

> Source: [Listcomputenodegroups](amazon_parallel_computing_service/apis/listcomputenodegroups.py)

<details>
<summary><code>def list_compute_node_groups(x_amz_target: XAmzTargetAwsParallelComputingServiceListcomputenodegroupsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all compute node groups associated with a cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.listcomputenodegroups.list_compute_node_groups(
        XAmzTargetAwsParallelComputingServiceListcomputenodegroupsApi.AWS_PARALLEL_COMPUTING_SERVICE_LIST_COMPUTE_NODE_GROUPS,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListComputeNodeGroupsErrorBody
```

**Async**

```python
try:
    await async_client.listcomputenodegroups.list_compute_node_groups(
        XAmzTargetAwsParallelComputingServiceListcomputenodegroupsApi.AWS_PARALLEL_COMPUTING_SERVICE_LIST_COMPUTE_NODE_GROUPS,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListComputeNodeGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsParallelComputingServiceListcomputenodegroupsApiOrStr](amazon_parallel_computing_service/models/enums/x_amz_target_aws_parallel_computing_service_listcomputenodegroups_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_parallel_computing_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_parallel_computing_service/core/exceptions.py)&#91;[ListComputeNodeGroupsErrorBody](amazon_parallel_computing_service/errors/list_compute_node_groups_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Listqueues

> Source: [Listqueues](amazon_parallel_computing_service/apis/listqueues.py)

<details>
<summary><code>def list_queues(x_amz_target: XAmzTargetAwsParallelComputingServiceListqueuesApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all queues associated with a cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.listqueues.list_queues(
        XAmzTargetAwsParallelComputingServiceListqueuesApi.AWS_PARALLEL_COMPUTING_SERVICE_LIST_QUEUES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListQueuesErrorBody
```

**Async**

```python
try:
    await async_client.listqueues.list_queues(
        XAmzTargetAwsParallelComputingServiceListqueuesApi.AWS_PARALLEL_COMPUTING_SERVICE_LIST_QUEUES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListQueuesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsParallelComputingServiceListqueuesApiOrStr](amazon_parallel_computing_service/models/enums/x_amz_target_aws_parallel_computing_service_listqueues_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_parallel_computing_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_parallel_computing_service/core/exceptions.py)&#91;[ListQueuesErrorBody](amazon_parallel_computing_service/errors/list_queues_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Registercomputenodegroupinstance

> Source: [Registercomputenodegroupinstance](amazon_parallel_computing_service/apis/registercomputenodegroupinstance.py)

<details>
<summary><code>def register_compute_node_group_instance(x_amz_target: XAmzTargetAwsParallelComputingServiceRegistercomputenodegroupinstanceApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API action isn't intended for you to use. PCS uses this API action to register the compute nodes it launches in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.registercomputenodegroupinstance.register_compute_node_group_instance(
        XAmzTargetAwsParallelComputingServiceRegistercomputenodegroupinstanceApi.AWS_PARALLEL_COMPUTING_SERVICE_REGISTER_COMPUTE_NODE_GROUP_INSTANCE,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterComputeNodeGroupInstanceErrorBody
```

**Async**

```python
try:
    await async_client.registercomputenodegroupinstance.register_compute_node_group_instance(
        XAmzTargetAwsParallelComputingServiceRegistercomputenodegroupinstanceApi.AWS_PARALLEL_COMPUTING_SERVICE_REGISTER_COMPUTE_NODE_GROUP_INSTANCE,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterComputeNodeGroupInstanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsParallelComputingServiceRegistercomputenodegroupinstanceApiOrStr](amazon_parallel_computing_service/models/enums/x_amz_target_aws_parallel_computing_service_registercomputenodegroupinstance_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_parallel_computing_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_parallel_computing_service/core/exceptions.py)&#91;[RegisterComputeNodeGroupInstanceErrorBody](amazon_parallel_computing_service/errors/register_compute_node_group_instance_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403, 500 | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## TagResource

> Source: [TagResource](amazon_parallel_computing_service/apis/tag_resource.py)

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetAwsParallelComputingServiceTagResourceApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds or edits tags on an PCS resource. Each tag consists of a tag key and a tag value. The tag key and tag value are case-sensitive strings. The tag value can be an empty (null) string. To add a tag, specify a new tag key and a tag value. To edit a tag, specify an existing tag key and a new tag value.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.tag_resource.tag_resource(
        XAmzTargetAwsParallelComputingServiceTagResourceApi.AWS_PARALLEL_COMPUTING_SERVICE_TAG_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    await async_client.tag_resource.tag_resource(
        XAmzTargetAwsParallelComputingServiceTagResourceApi.AWS_PARALLEL_COMPUTING_SERVICE_TAG_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsParallelComputingServiceTagResourceApiOrStr](amazon_parallel_computing_service/models/enums/x_amz_target_aws_parallel_computing_service_tag_resource_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_parallel_computing_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_parallel_computing_service/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_parallel_computing_service/errors/tag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 402, 404 | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## UntagResource

> Source: [UntagResource](amazon_parallel_computing_service/apis/untag_resource.py)

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetAwsParallelComputingServiceUntagResourceApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes tags from an PCS resource. To delete a tag, specify the tag key and the Amazon Resource Name (ARN) of the PCS resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.untag_resource.untag_resource(
        XAmzTargetAwsParallelComputingServiceUntagResourceApi.AWS_PARALLEL_COMPUTING_SERVICE_UNTAG_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    await async_client.untag_resource.untag_resource(
        XAmzTargetAwsParallelComputingServiceUntagResourceApi.AWS_PARALLEL_COMPUTING_SERVICE_UNTAG_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsParallelComputingServiceUntagResourceApiOrStr](amazon_parallel_computing_service/models/enums/x_amz_target_aws_parallel_computing_service_untag_resource_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_parallel_computing_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_parallel_computing_service/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_parallel_computing_service/errors/untag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Updatecluster

> Source: [Updatecluster](amazon_parallel_computing_service/apis/updatecluster.py)

<details>
<summary><code>def update_cluster(x_amz_target: XAmzTargetAwsParallelComputingServiceUpdateclusterApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a cluster configuration. You can update the scheduler version, modify scheduler settings, and update accounting configuration for an existing cluster. For more information about updating the scheduler version, see Updating the scheduler version on a cluster in the PCS User Guide. You can only update clusters that are in ACTIVE, UPDATE_FAILED, or SUSPENDED state. All associated resources (queues and compute node groups) must be in ACTIVE state before you can update the cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.updatecluster.update_cluster(
        XAmzTargetAwsParallelComputingServiceUpdateclusterApi.AWS_PARALLEL_COMPUTING_SERVICE_UPDATE_CLUSTER
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateClusterErrorBody
```

**Async**

```python
try:
    await async_client.updatecluster.update_cluster(
        XAmzTargetAwsParallelComputingServiceUpdateclusterApi.AWS_PARALLEL_COMPUTING_SERVICE_UPDATE_CLUSTER
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsParallelComputingServiceUpdateclusterApiOrStr](amazon_parallel_computing_service/models/enums/x_amz_target_aws_parallel_computing_service_updatecluster_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_parallel_computing_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_parallel_computing_service/core/exceptions.py)&#91;[UpdateClusterErrorBody](amazon_parallel_computing_service/errors/update_cluster_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Updatecomputenodegroup

> Source: [Updatecomputenodegroup](amazon_parallel_computing_service/apis/updatecomputenodegroup.py)

<details>
<summary><code>def update_compute_node_group(x_amz_target: XAmzTargetAwsParallelComputingServiceUpdatecomputenodegroupApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a compute node group. You can update many of the fields related to your compute node group including the configurations for networking, compute nodes, and settings specific to your scheduler (such as Slurm).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.updatecomputenodegroup.update_compute_node_group(
        XAmzTargetAwsParallelComputingServiceUpdatecomputenodegroupApi.AWS_PARALLEL_COMPUTING_SERVICE_UPDATE_COMPUTE_NODE_GROUP,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateComputeNodeGroupErrorBody
```

**Async**

```python
try:
    await async_client.updatecomputenodegroup.update_compute_node_group(
        XAmzTargetAwsParallelComputingServiceUpdatecomputenodegroupApi.AWS_PARALLEL_COMPUTING_SERVICE_UPDATE_COMPUTE_NODE_GROUP,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateComputeNodeGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsParallelComputingServiceUpdatecomputenodegroupApiOrStr](amazon_parallel_computing_service/models/enums/x_amz_target_aws_parallel_computing_service_updatecomputenodegroup_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_parallel_computing_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_parallel_computing_service/core/exceptions.py)&#91;[UpdateComputeNodeGroupErrorBody](amazon_parallel_computing_service/errors/update_compute_node_group_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Updatequeue

> Source: [Updatequeue](amazon_parallel_computing_service/apis/updatequeue.py)

<details>
<summary><code>def update_queue(x_amz_target: XAmzTargetAwsParallelComputingServiceUpdatequeueApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the compute node group configuration of a queue. Use this API to change the compute node groups that the queue can send jobs to.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.updatequeue.update_queue(
        XAmzTargetAwsParallelComputingServiceUpdatequeueApi.AWS_PARALLEL_COMPUTING_SERVICE_UPDATE_QUEUE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateQueueErrorBody
```

**Async**

```python
try:
    await async_client.updatequeue.update_queue(
        XAmzTargetAwsParallelComputingServiceUpdatequeueApi.AWS_PARALLEL_COMPUTING_SERVICE_UPDATE_QUEUE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateQueueErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsParallelComputingServiceUpdatequeueApiOrStr](amazon_parallel_computing_service/models/enums/x_amz_target_aws_parallel_computing_service_updatequeue_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_parallel_computing_service/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_parallel_computing_service/core/exceptions.py)&#91;[UpdateQueueErrorBody](amazon_parallel_computing_service/errors/update_queue_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_parallel_computing_service/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

