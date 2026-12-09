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
from ..errors.register_compute_node_group_instance_error import (
    RegisterComputeNodeGroupInstanceErrorBody,
    register_compute_node_group_instance_error_mapper,
)
from ..models.enums.x_amz_target_aws_parallel_computing_service_registercomputenodegroupinstance_api import (
    XAmzTargetAwsParallelComputingServiceRegistercomputenodegroupinstanceApiOrStr,
)
from ..server.server import Server


class Registercomputenodegroupinstance:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RegistercomputenodegroupinstanceWithRawResponse(client, server, auth)

    def register_compute_node_group_instance(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceRegistercomputenodegroupinstanceApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """This API action isn't intended for you to use. PCS uses this API action to register the compute nodes it
        launches in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.register_compute_node_group_instance(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> RegistercomputenodegroupinstanceWithRawResponse:
        return self._with_raw_response


class AsyncRegistercomputenodegroupinstance:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRegistercomputenodegroupinstanceWithRawResponse(client, server, auth)

    async def register_compute_node_group_instance(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceRegistercomputenodegroupinstanceApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This API action isn't intended for you to use. PCS uses this API action to register the compute nodes it
        launches in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.register_compute_node_group_instance(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRegistercomputenodegroupinstanceWithRawResponse:
        return self._with_raw_response


class RegistercomputenodegroupinstanceWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def register_compute_node_group_instance(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceRegistercomputenodegroupinstanceApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterComputeNodeGroupInstanceErrorBody]:
        """This API action isn't intended for you to use. PCS uses this API action to register the compute nodes it
        launches in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RegisterComputeNodeGroupInstance"),
            headers=[
                param[XAmzTargetAwsParallelComputingServiceRegistercomputenodegroupinstanceApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=register_compute_node_group_instance_error_mapper,
            request_options=request_options,
        )


class AsyncRegistercomputenodegroupinstanceWithRawResponse(
    SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]
):
    async def register_compute_node_group_instance(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceRegistercomputenodegroupinstanceApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterComputeNodeGroupInstanceErrorBody]:
        """This API action isn't intended for you to use. PCS uses this API action to register the compute nodes it
        launches in your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RegisterComputeNodeGroupInstance"),
            headers=[
                param[XAmzTargetAwsParallelComputingServiceRegistercomputenodegroupinstanceApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=register_compute_node_group_instance_error_mapper,
            request_options=request_options,
        )
