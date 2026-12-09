<!-- Generated file — do not edit; regenerated with the SDK. -->

# Registercomputenodegroupinstance — operations

Accessor: `client.registercomputenodegroupinstance` · Source: `amazon_parallel_computing_service/apis/registercomputenodegroupinstance.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.registercomputenodegroupinstance.register_compute_node_group_instance

- **Route**: `POST /#RegisterComputeNodeGroupInstance`
- **Auth**: `sigv4`
- **Signature**: `def register_compute_node_group_instance(x_amz_target: XAmzTargetAwsParallelComputingServiceRegistercomputenodegroupinstanceApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RegisterComputeNodeGroupInstanceErrorBody]`
- **Error**: `RegisterComputeNodeGroupInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [403, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsParallelComputingServiceRegistercomputenodegroupinstanceApiOrStr` | `amazon_parallel_computing_service/models/enums/x_amz_target_aws_parallel_computing_service_registercomputenodegroupinstance_api.py` |
| `RegisterComputeNodeGroupInstanceErrorBody` | `amazon_parallel_computing_service/errors/register_compute_node_group_instance_error.py` |

