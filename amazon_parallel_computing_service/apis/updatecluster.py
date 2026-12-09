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
from ..errors.update_cluster_error import UpdateClusterErrorBody, update_cluster_error_mapper
from ..models.enums.x_amz_target_aws_parallel_computing_service_updatecluster_api import (
    XAmzTargetAwsParallelComputingServiceUpdateclusterApiOrStr,
)
from ..server.server import Server


class Updatecluster:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UpdateclusterWithRawResponse(client, server, auth)

    def update_cluster(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceUpdateclusterApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a cluster configuration. You can update the scheduler version, modify scheduler settings, and update
        accounting configuration for an existing cluster. For more information about updating the scheduler version, see
        Updating the scheduler version on a cluster in the PCS User Guide. You can only update clusters that are in
        ACTIVE, UPDATE_FAILED, or SUSPENDED state. All associated resources (queues and compute node groups) must be in
        ACTIVE state before you can update the cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_cluster(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> UpdateclusterWithRawResponse:
        return self._with_raw_response


class AsyncUpdatecluster:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUpdateclusterWithRawResponse(client, server, auth)

    async def update_cluster(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceUpdateclusterApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a cluster configuration. You can update the scheduler version, modify scheduler settings, and update
        accounting configuration for an existing cluster. For more information about updating the scheduler version, see
        Updating the scheduler version on a cluster in the PCS User Guide. You can only update clusters that are in
        ACTIVE, UPDATE_FAILED, or SUSPENDED state. All associated resources (queues and compute node groups) must be in
        ACTIVE state before you can update the cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_cluster(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncUpdateclusterWithRawResponse:
        return self._with_raw_response


class UpdateclusterWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def update_cluster(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceUpdateclusterApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateClusterErrorBody]:
        """Updates a cluster configuration. You can update the scheduler version, modify scheduler settings, and update
        accounting configuration for an existing cluster. For more information about updating the scheduler version, see
        Updating the scheduler version on a cluster in the PCS User Guide. You can only update clusters that are in
        ACTIVE, UPDATE_FAILED, or SUSPENDED state. All associated resources (queues and compute node groups) must be in
        ACTIVE state before you can update the cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateCluster"),
            headers=[
                param[XAmzTargetAwsParallelComputingServiceUpdateclusterApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_cluster_error_mapper,
            request_options=request_options,
        )


class AsyncUpdateclusterWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def update_cluster(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceUpdateclusterApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateClusterErrorBody]:
        """Updates a cluster configuration. You can update the scheduler version, modify scheduler settings, and update
        accounting configuration for an existing cluster. For more information about updating the scheduler version, see
        Updating the scheduler version on a cluster in the PCS User Guide. You can only update clusters that are in
        ACTIVE, UPDATE_FAILED, or SUSPENDED state. All associated resources (queues and compute node groups) must be in
        ACTIVE state before you can update the cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateCluster"),
            headers=[
                param[XAmzTargetAwsParallelComputingServiceUpdateclusterApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_cluster_error_mapper,
            request_options=request_options,
        )
