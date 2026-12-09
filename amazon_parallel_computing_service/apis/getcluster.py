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
from ..errors.get_cluster_error import GetClusterErrorBody, get_cluster_error_mapper
from ..models.enums.x_amz_target_aws_parallel_computing_service_getcluster_api import (
    XAmzTargetAwsParallelComputingServiceGetclusterApiOrStr,
)
from ..server.server import Server


class Getcluster:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GetclusterWithRawResponse(client, server, auth)

    def get_cluster(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceGetclusterApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns detailed information about a running cluster in your account. This API action provides networking
        information, endpoint information for communication with the scheduler, and provisioning status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_cluster(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> GetclusterWithRawResponse:
        return self._with_raw_response


class AsyncGetcluster:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGetclusterWithRawResponse(client, server, auth)

    async def get_cluster(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceGetclusterApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns detailed information about a running cluster in your account. This API action provides networking
        information, endpoint information for communication with the scheduler, and provisioning status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_cluster(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncGetclusterWithRawResponse:
        return self._with_raw_response


class GetclusterWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_cluster(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceGetclusterApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetClusterErrorBody]:
        """Returns detailed information about a running cluster in your account. This API action provides networking
        information, endpoint information for communication with the scheduler, and provisioning status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCluster"),
            headers=[
                param[XAmzTargetAwsParallelComputingServiceGetclusterApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_cluster_error_mapper,
            request_options=request_options,
        )


class AsyncGetclusterWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_cluster(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceGetclusterApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetClusterErrorBody]:
        """Returns detailed information about a running cluster in your account. This API action provides networking
        information, endpoint information for communication with the scheduler, and provisioning status.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCluster"),
            headers=[
                param[XAmzTargetAwsParallelComputingServiceGetclusterApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_cluster_error_mapper,
            request_options=request_options,
        )
