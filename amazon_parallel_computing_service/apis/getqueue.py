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
from ..errors.get_queue_error import GetQueueErrorBody, get_queue_error_mapper
from ..models.enums.x_amz_target_aws_parallel_computing_service_getqueue_api import (
    XAmzTargetAwsParallelComputingServiceGetqueueApiOrStr,
)
from ..server.server import Server


class Getqueue:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GetqueueWithRawResponse(client, server, auth)

    def get_queue(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceGetqueueApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns detailed information about a queue. The information includes the compute node groups that the queue
        uses to schedule jobs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_queue(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> GetqueueWithRawResponse:
        return self._with_raw_response


class AsyncGetqueue:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGetqueueWithRawResponse(client, server, auth)

    async def get_queue(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceGetqueueApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns detailed information about a queue. The information includes the compute node groups that the queue
        uses to schedule jobs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_queue(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncGetqueueWithRawResponse:
        return self._with_raw_response


class GetqueueWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_queue(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceGetqueueApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetQueueErrorBody]:
        """Returns detailed information about a queue. The information includes the compute node groups that the queue
        uses to schedule jobs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetQueue"),
            headers=[
                param[XAmzTargetAwsParallelComputingServiceGetqueueApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_queue_error_mapper,
            request_options=request_options,
        )


class AsyncGetqueueWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_queue(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceGetqueueApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetQueueErrorBody]:
        """Returns detailed information about a queue. The information includes the compute node groups that the queue
        uses to schedule jobs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetQueue"),
            headers=[
                param[XAmzTargetAwsParallelComputingServiceGetqueueApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_queue_error_mapper,
            request_options=request_options,
        )
