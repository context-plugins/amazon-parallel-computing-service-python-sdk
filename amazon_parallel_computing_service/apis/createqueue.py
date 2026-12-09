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
from ..errors.create_queue_error import CreateQueueErrorBody, create_queue_error_mapper
from ..models.enums.x_amz_target_aws_parallel_computing_service_createqueue_api import (
    XAmzTargetAwsParallelComputingServiceCreatequeueApiOrStr,
)
from ..server.server import Server


class Createqueue:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CreatequeueWithRawResponse(client, server, auth)

    def create_queue(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceCreatequeueApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a job queue. You must associate 1 or more compute node groups with the queue. You can associate 1
        compute node group with multiple queues.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_queue(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> CreatequeueWithRawResponse:
        return self._with_raw_response


class AsyncCreatequeue:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCreatequeueWithRawResponse(client, server, auth)

    async def create_queue(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceCreatequeueApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a job queue. You must associate 1 or more compute node groups with the queue. You can associate 1
        compute node group with multiple queues.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_queue(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCreatequeueWithRawResponse:
        return self._with_raw_response


class CreatequeueWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_queue(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceCreatequeueApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateQueueErrorBody]:
        """Creates a job queue. You must associate 1 or more compute node groups with the queue. You can associate 1
        compute node group with multiple queues.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateQueue"),
            headers=[
                param[XAmzTargetAwsParallelComputingServiceCreatequeueApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_queue_error_mapper,
            request_options=request_options,
        )


class AsyncCreatequeueWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_queue(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceCreatequeueApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateQueueErrorBody]:
        """Creates a job queue. You must associate 1 or more compute node groups with the queue. You can associate 1
        compute node group with multiple queues.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateQueue"),
            headers=[
                param[XAmzTargetAwsParallelComputingServiceCreatequeueApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_queue_error_mapper,
            request_options=request_options,
        )
