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
from ..errors.update_queue_error import UpdateQueueErrorBody, update_queue_error_mapper
from ..models.enums.x_amz_target_aws_parallel_computing_service_updatequeue_api import (
    XAmzTargetAwsParallelComputingServiceUpdatequeueApiOrStr,
)
from ..server.server import Server


class Updatequeue:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UpdatequeueWithRawResponse(client, server, auth)

    def update_queue(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceUpdatequeueApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the compute node group configuration of a queue. Use this API to change the compute node groups that
        the queue can send jobs to.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_queue(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> UpdatequeueWithRawResponse:
        return self._with_raw_response


class AsyncUpdatequeue:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUpdatequeueWithRawResponse(client, server, auth)

    async def update_queue(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceUpdatequeueApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the compute node group configuration of a queue. Use this API to change the compute node groups that
        the queue can send jobs to.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_queue(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncUpdatequeueWithRawResponse:
        return self._with_raw_response


class UpdatequeueWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def update_queue(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceUpdatequeueApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateQueueErrorBody]:
        """Updates the compute node group configuration of a queue. Use this API to change the compute node groups that
        the queue can send jobs to.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateQueue"),
            headers=[
                param[XAmzTargetAwsParallelComputingServiceUpdatequeueApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_queue_error_mapper,
            request_options=request_options,
        )


class AsyncUpdatequeueWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def update_queue(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceUpdatequeueApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateQueueErrorBody]:
        """Updates the compute node group configuration of a queue. Use this API to change the compute node groups that
        the queue can send jobs to.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateQueue"),
            headers=[
                param[XAmzTargetAwsParallelComputingServiceUpdatequeueApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_queue_error_mapper,
            request_options=request_options,
        )
