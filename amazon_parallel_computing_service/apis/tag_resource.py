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
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..models.enums.x_amz_target_aws_parallel_computing_service_tag_resource_api import (
    XAmzTargetAwsParallelComputingServiceTagResourceApiOrStr,
)
from ..server.server import Server


class TagResource:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TagResourceWithRawResponse(client, server, auth)

    def tag_resource(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceTagResourceApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or edits tags on an PCS resource. Each tag consists of a tag key and a tag value. The tag key and tag
        value are case-sensitive strings. The tag value can be an empty (null) string. To add a tag, specify a new tag
        key and a tag value. To edit a tag, specify an existing tag key and a new tag value.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ServiceQuotaExceededException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> TagResourceWithRawResponse:
        return self._with_raw_response


class AsyncTagResource:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTagResourceWithRawResponse(client, server, auth)

    async def tag_resource(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceTagResourceApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or edits tags on an PCS resource. Each tag consists of a tag key and a tag value. The tag key and tag
        value are case-sensitive strings. The tag value can be an empty (null) string. To add a tag, specify a new tag
        key and a tag value. To edit a tag, specify an existing tag key and a new tag value.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ServiceQuotaExceededException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTagResourceWithRawResponse:
        return self._with_raw_response


class TagResourceWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def tag_resource(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceTagResourceApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Adds or edits tags on an PCS resource. Each tag consists of a tag key and a tag value. The tag key and tag
        value are case-sensitive strings. The tag value can be an empty (null) string. To add a tag, specify a new tag
        key and a tag value. To edit a tag, specify an existing tag key and a new tag value.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetAwsParallelComputingServiceTagResourceApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )


class AsyncTagResourceWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def tag_resource(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceTagResourceApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Adds or edits tags on an PCS resource. Each tag consists of a tag key and a tag value. The tag key and tag
        value are case-sensitive strings. The tag value can be an empty (null) string. To add a tag, specify a new tag
        key and a tag value. To edit a tag, specify an existing tag key and a new tag value.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetAwsParallelComputingServiceTagResourceApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )
