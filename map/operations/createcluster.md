<!-- Generated file — do not edit; regenerated with the SDK. -->

# Createcluster — operations

Accessor: `client.createcluster` · Source: `amazon_parallel_computing_service/apis/createcluster.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.createcluster.create_cluster

- **Route**: `POST /#CreateCluster`
- **Auth**: `sigv4`
- **Signature**: `def create_cluster(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateClusterErrorBody]`
- **Error**: `CreateClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_parallel_computing_service/models/enums/x_amz_target.py` |
| `CreateClusterErrorBody` | `amazon_parallel_computing_service/errors/create_cluster_error.py` |

