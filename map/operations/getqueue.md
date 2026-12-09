<!-- Generated file — do not edit; regenerated with the SDK. -->

# Getqueue — operations

Accessor: `client.getqueue` · Source: `amazon_parallel_computing_service/apis/getqueue.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.getqueue.get_queue

- **Route**: `POST /#GetQueue`
- **Auth**: `sigv4`
- **Signature**: `def get_queue(x_amz_target: XAmzTargetAwsParallelComputingServiceGetqueueApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetQueueErrorBody]`
- **Error**: `GetQueueErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsParallelComputingServiceGetqueueApiOrStr` | `amazon_parallel_computing_service/models/enums/x_amz_target_aws_parallel_computing_service_getqueue_api.py` |
| `GetQueueErrorBody` | `amazon_parallel_computing_service/errors/get_queue_error.py` |

