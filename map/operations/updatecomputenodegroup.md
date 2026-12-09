<!-- Generated file — do not edit; regenerated with the SDK. -->

# Updatecomputenodegroup — operations

Accessor: `client.updatecomputenodegroup` · Source: `amazon_parallel_computing_service/apis/updatecomputenodegroup.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.updatecomputenodegroup.update_compute_node_group

- **Route**: `POST /#UpdateComputeNodeGroup`
- **Auth**: `sigv4`
- **Signature**: `def update_compute_node_group(x_amz_target: XAmzTargetAwsParallelComputingServiceUpdatecomputenodegroupApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateComputeNodeGroupErrorBody]`
- **Error**: `UpdateComputeNodeGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsParallelComputingServiceUpdatecomputenodegroupApiOrStr` | `amazon_parallel_computing_service/models/enums/x_amz_target_aws_parallel_computing_service_updatecomputenodegroup_api.py` |
| `UpdateComputeNodeGroupErrorBody` | `amazon_parallel_computing_service/errors/update_compute_node_group_error.py` |

