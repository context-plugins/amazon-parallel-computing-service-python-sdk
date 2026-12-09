<!-- Generated file — do not edit; regenerated with the SDK. -->

# Deletecluster — operations

Accessor: `client.deletecluster` · Source: `amazon_parallel_computing_service/apis/deletecluster.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.deletecluster.delete_cluster

- **Route**: `POST /#DeleteCluster`
- **Auth**: `sigv4`
- **Signature**: `def delete_cluster(x_amz_target: XAmzTargetAwsParallelComputingServiceDeleteclusterApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteClusterErrorBody]`
- **Error**: `DeleteClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsParallelComputingServiceDeleteclusterApiOrStr` | `amazon_parallel_computing_service/models/enums/x_amz_target_aws_parallel_computing_service_deletecluster_api.py` |
| `DeleteClusterErrorBody` | `amazon_parallel_computing_service/errors/delete_cluster_error.py` |

