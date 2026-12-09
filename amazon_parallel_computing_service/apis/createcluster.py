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
from ..errors.create_cluster_error import CreateClusterErrorBody, create_cluster_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..server.server import Server


class Createcluster:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CreateclusterWithRawResponse(client, server, auth)

    def create_cluster(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a cluster in your account. PCS creates the cluster controller in a service-owned account. The cluster
        controller communicates with the cluster resources in your account. The subnets and security groups for the
        cluster must already exist before you use this API action. It takes time for PCS to create the cluster. The
        cluster is in a Creating state until it is ready to use. There can only be 1 cluster in a Creating state per
        Amazon Web Services Region per Amazon Web Services account. CreateCluster fails with a
        ServiceQuotaExceededException if there is already a cluster in a Creating state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_cluster(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> CreateclusterWithRawResponse:
        return self._with_raw_response


class AsyncCreatecluster:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCreateclusterWithRawResponse(client, server, auth)

    async def create_cluster(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a cluster in your account. PCS creates the cluster controller in a service-owned account. The cluster
        controller communicates with the cluster resources in your account. The subnets and security groups for the
        cluster must already exist before you use this API action. It takes time for PCS to create the cluster. The
        cluster is in a Creating state until it is ready to use. There can only be 1 cluster in a Creating state per
        Amazon Web Services Region per Amazon Web Services account. CreateCluster fails with a
        ServiceQuotaExceededException if there is already a cluster in a Creating state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_cluster(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCreateclusterWithRawResponse:
        return self._with_raw_response


class CreateclusterWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_cluster(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateClusterErrorBody]:
        """Creates a cluster in your account. PCS creates the cluster controller in a service-owned account. The cluster
        controller communicates with the cluster resources in your account. The subnets and security groups for the
        cluster must already exist before you use this API action. It takes time for PCS to create the cluster. The
        cluster is in a Creating state until it is ready to use. There can only be 1 cluster in a Creating state per
        Amazon Web Services Region per Amazon Web Services account. CreateCluster fails with a
        ServiceQuotaExceededException if there is already a cluster in a Creating state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateCluster"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_cluster_error_mapper,
            request_options=request_options,
        )


class AsyncCreateclusterWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_cluster(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateClusterErrorBody]:
        """Creates a cluster in your account. PCS creates the cluster controller in a service-owned account. The cluster
        controller communicates with the cluster resources in your account. The subnets and security groups for the
        cluster must already exist before you use this API action. It takes time for PCS to create the cluster. The
        cluster is in a Creating state until it is ready to use. There can only be 1 cluster in a Creating state per
        Amazon Web Services Region per Amazon Web Services account. CreateCluster fails with a
        ServiceQuotaExceededException if there is already a cluster in a Creating state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateCluster"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_cluster_error_mapper,
            request_options=request_options,
        )
