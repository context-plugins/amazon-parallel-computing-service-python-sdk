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
from ..errors.delete_cluster_error import DeleteClusterErrorBody, delete_cluster_error_mapper
from ..models.enums.x_amz_target_aws_parallel_computing_service_deletecluster_api import (
    XAmzTargetAwsParallelComputingServiceDeleteclusterApiOrStr,
)
from ..server.server import Server


class Deletecluster:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DeleteclusterWithRawResponse(client, server, auth)

    def delete_cluster(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceDeleteclusterApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a cluster and all its linked resources. You must delete all queues and compute node groups associated
        with the cluster before you can delete the cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_cluster(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> DeleteclusterWithRawResponse:
        return self._with_raw_response


class AsyncDeletecluster:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDeleteclusterWithRawResponse(client, server, auth)

    async def delete_cluster(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceDeleteclusterApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a cluster and all its linked resources. You must delete all queues and compute node groups associated
        with the cluster before you can delete the cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_cluster(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDeleteclusterWithRawResponse:
        return self._with_raw_response


class DeleteclusterWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_cluster(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceDeleteclusterApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteClusterErrorBody]:
        """Deletes a cluster and all its linked resources. You must delete all queues and compute node groups associated
        with the cluster before you can delete the cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteCluster"),
            headers=[
                param[XAmzTargetAwsParallelComputingServiceDeleteclusterApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_cluster_error_mapper,
            request_options=request_options,
        )


class AsyncDeleteclusterWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_cluster(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceDeleteclusterApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteClusterErrorBody]:
        """Deletes a cluster and all its linked resources. You must delete all queues and compute node groups associated
        with the cluster before you can delete the cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteCluster"),
            headers=[
                param[XAmzTargetAwsParallelComputingServiceDeleteclusterApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_cluster_error_mapper,
            request_options=request_options,
        )
