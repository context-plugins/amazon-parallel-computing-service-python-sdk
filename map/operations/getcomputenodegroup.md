<!-- Generated file — do not edit; regenerated with the SDK. -->

# Getcomputenodegroup — operations

Accessor: `client.getcomputenodegroup` · Source: `amazon_parallel_computing_service/apis/getcomputenodegroup.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.getcomputenodegroup.get_compute_node_group

- **Route**: `POST /#GetComputeNodeGroup`
- **Auth**: `sigv4`
- **Signature**: `def get_compute_node_group(x_amz_target: XAmzTargetAwsParallelComputingServiceGetcomputenodegroupApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetComputeNodeGroupErrorBody]`
- **Error**: `GetComputeNodeGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsParallelComputingServiceGetcomputenodegroupApiOrStr` | `amazon_parallel_computing_service/models/enums/x_amz_target_aws_parallel_computing_service_getcomputenodegroup_api.py` |
| `GetComputeNodeGroupErrorBody` | `amazon_parallel_computing_service/errors/get_compute_node_group_error.py` |

