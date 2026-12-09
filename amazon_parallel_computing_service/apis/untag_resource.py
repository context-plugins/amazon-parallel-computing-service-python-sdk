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
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..models.enums.x_amz_target_aws_parallel_computing_service_untag_resource_api import (
    XAmzTargetAwsParallelComputingServiceUntagResourceApiOrStr,
)
from ..server.server import Server


class UntagResource:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UntagResourceWithRawResponse(client, server, auth)

    def untag_resource(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceUntagResourceApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes tags from an PCS resource. To delete a tag, specify the tag key and the Amazon Resource Name (ARN) of
        the PCS resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> UntagResourceWithRawResponse:
        return self._with_raw_response


class AsyncUntagResource:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUntagResourceWithRawResponse(client, server, auth)

    async def untag_resource(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceUntagResourceApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes tags from an PCS resource. To delete a tag, specify the tag key and the Amazon Resource Name (ARN) of
        the PCS resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncUntagResourceWithRawResponse:
        return self._with_raw_response


class UntagResourceWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def untag_resource(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceUntagResourceApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Deletes tags from an PCS resource. To delete a tag, specify the tag key and the Amazon Resource Name (ARN) of
        the PCS resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetAwsParallelComputingServiceUntagResourceApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )


class AsyncUntagResourceWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def untag_resource(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceUntagResourceApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Deletes tags from an PCS resource. To delete a tag, specify the tag key and the Amazon Resource Name (ARN) of
        the PCS resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetAwsParallelComputingServiceUntagResourceApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )
