from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.delete_compute_node_group_error import (
    DeleteComputeNodeGroupErrorBody,
    delete_compute_node_group_error_mapper,
)
from ..models.enums.x_amz_target_aws_parallel_computing_service_deletecomputenodegroup_api import (
    XAmzTargetAwsParallelComputingServiceDeletecomputenodegroupApiOrStr,
)
from ..server.server import Server


class Deletecomputenodegroup:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DeletecomputenodegroupWithRawResponse(client, server, auth)

    def delete_compute_node_group(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceDeletecomputenodegroupApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a compute node group. You must delete all queues associated with the compute node group first.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_compute_node_group(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> DeletecomputenodegroupWithRawResponse:
        return self._with_raw_response


class AsyncDeletecomputenodegroup:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDeletecomputenodegroupWithRawResponse(client, server, auth)

    async def delete_compute_node_group(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceDeletecomputenodegroupApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a compute node group. You must delete all queues associated with the compute node group first.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_compute_node_group(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDeletecomputenodegroupWithRawResponse:
        return self._with_raw_response


class DeletecomputenodegroupWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_compute_node_group(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceDeletecomputenodegroupApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteComputeNodeGroupErrorBody]:
        """Deletes a compute node group. You must delete all queues associated with the compute node group first.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteComputeNodeGroup"),
            headers=[
                param[XAmzTargetAwsParallelComputingServiceDeletecomputenodegroupApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_compute_node_group_error_mapper,
            request_options=request_options,
        )


class AsyncDeletecomputenodegroupWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_compute_node_group(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceDeletecomputenodegroupApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteComputeNodeGroupErrorBody]:
        """Deletes a compute node group. You must delete all queues associated with the compute node group first.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteComputeNodeGroup"),
            headers=[
                param[XAmzTargetAwsParallelComputingServiceDeletecomputenodegroupApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_compute_node_group_error_mapper,
            request_options=request_options,
        )
