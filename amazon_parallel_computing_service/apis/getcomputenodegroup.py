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
from ..errors.get_compute_node_group_error import GetComputeNodeGroupErrorBody, get_compute_node_group_error_mapper
from ..models.enums.x_amz_target_aws_parallel_computing_service_getcomputenodegroup_api import (
    XAmzTargetAwsParallelComputingServiceGetcomputenodegroupApiOrStr,
)
from ..server.server import Server


class Getcomputenodegroup:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GetcomputenodegroupWithRawResponse(client, server, auth)

    def get_compute_node_group(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceGetcomputenodegroupApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns detailed information about a compute node group. This API action provides networking information, EC2
        instance type, compute node group status, and scheduler (such as Slurm) configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_compute_node_group(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> GetcomputenodegroupWithRawResponse:
        return self._with_raw_response


class AsyncGetcomputenodegroup:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGetcomputenodegroupWithRawResponse(client, server, auth)

    async def get_compute_node_group(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceGetcomputenodegroupApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns detailed information about a compute node group. This API action provides networking information, EC2
        instance type, compute node group status, and scheduler (such as Slurm) configuration.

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
            await self._with_raw_response.get_compute_node_group(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncGetcomputenodegroupWithRawResponse:
        return self._with_raw_response


class GetcomputenodegroupWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_compute_node_group(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceGetcomputenodegroupApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetComputeNodeGroupErrorBody]:
        """Returns detailed information about a compute node group. This API action provides networking information, EC2
        instance type, compute node group status, and scheduler (such as Slurm) configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetComputeNodeGroup"),
            headers=[
                param[XAmzTargetAwsParallelComputingServiceGetcomputenodegroupApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_compute_node_group_error_mapper,
            request_options=request_options,
        )


class AsyncGetcomputenodegroupWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_compute_node_group(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceGetcomputenodegroupApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetComputeNodeGroupErrorBody]:
        """Returns detailed information about a compute node group. This API action provides networking information, EC2
        instance type, compute node group status, and scheduler (such as Slurm) configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetComputeNodeGroup"),
            headers=[
                param[XAmzTargetAwsParallelComputingServiceGetcomputenodegroupApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_compute_node_group_error_mapper,
            request_options=request_options,
        )
