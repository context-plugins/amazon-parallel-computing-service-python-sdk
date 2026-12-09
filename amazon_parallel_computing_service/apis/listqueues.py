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
from ..errors.list_queues_error import ListQueuesErrorBody, list_queues_error_mapper
from ..models.enums.x_amz_target_aws_parallel_computing_service_listqueues_api import (
    XAmzTargetAwsParallelComputingServiceListqueuesApiOrStr,
)
from ..server.server import Server


class Listqueues:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListqueuesWithRawResponse(client, server, auth)

    def list_queues(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceListqueuesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of all queues associated with a cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_queues(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ListqueuesWithRawResponse:
        return self._with_raw_response


class AsyncListqueues:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListqueuesWithRawResponse(client, server, auth)

    async def list_queues(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceListqueuesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of all queues associated with a cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_queues(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncListqueuesWithRawResponse:
        return self._with_raw_response


class ListqueuesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_queues(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceListqueuesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListQueuesErrorBody]:
        """Returns a list of all queues associated with a cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListQueues"),
            headers=[
                param[XAmzTargetAwsParallelComputingServiceListqueuesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_queues_error_mapper,
            request_options=request_options,
        )


class AsyncListqueuesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_queues(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceListqueuesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListQueuesErrorBody]:
        """Returns a list of all queues associated with a cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListQueues"),
            headers=[
                param[XAmzTargetAwsParallelComputingServiceListqueuesApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_queues_error_mapper,
            request_options=request_options,
        )
