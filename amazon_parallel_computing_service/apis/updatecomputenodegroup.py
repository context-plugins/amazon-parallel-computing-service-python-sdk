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
from ..errors.update_compute_node_group_error import (
    UpdateComputeNodeGroupErrorBody,
    update_compute_node_group_error_mapper,
)
from ..models.enums.x_amz_target_aws_parallel_computing_service_updatecomputenodegroup_api import (
    XAmzTargetAwsParallelComputingServiceUpdatecomputenodegroupApiOrStr,
)
from ..server.server import Server


class Updatecomputenodegroup:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UpdatecomputenodegroupWithRawResponse(client, server, auth)

    def update_compute_node_group(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceUpdatecomputenodegroupApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a compute node group. You can update many of the fields related to your compute node group including
        the configurations for networking, compute nodes, and settings specific to your scheduler (such as Slurm).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_compute_node_group(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> UpdatecomputenodegroupWithRawResponse:
        return self._with_raw_response


class AsyncUpdatecomputenodegroup:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUpdatecomputenodegroupWithRawResponse(client, server, auth)

    async def update_compute_node_group(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceUpdatecomputenodegroupApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a compute node group. You can update many of the fields related to your compute node group including
        the configurations for networking, compute nodes, and settings specific to your scheduler (such as Slurm).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_compute_node_group(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncUpdatecomputenodegroupWithRawResponse:
        return self._with_raw_response


class UpdatecomputenodegroupWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def update_compute_node_group(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceUpdatecomputenodegroupApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateComputeNodeGroupErrorBody]:
        """Updates a compute node group. You can update many of the fields related to your compute node group including
        the configurations for networking, compute nodes, and settings specific to your scheduler (such as Slurm).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateComputeNodeGroup"),
            headers=[
                param[XAmzTargetAwsParallelComputingServiceUpdatecomputenodegroupApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_compute_node_group_error_mapper,
            request_options=request_options,
        )


class AsyncUpdatecomputenodegroupWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def update_compute_node_group(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceUpdatecomputenodegroupApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateComputeNodeGroupErrorBody]:
        """Updates a compute node group. You can update many of the fields related to your compute node group including
        the configurations for networking, compute nodes, and settings specific to your scheduler (such as Slurm).

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateComputeNodeGroup"),
            headers=[
                param[XAmzTargetAwsParallelComputingServiceUpdatecomputenodegroupApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_compute_node_group_error_mapper,
            request_options=request_options,
        )
