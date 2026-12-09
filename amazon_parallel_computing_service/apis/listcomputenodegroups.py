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
from ..errors.list_compute_node_groups_error import (
    ListComputeNodeGroupsErrorBody,
    list_compute_node_groups_error_mapper,
)
from ..models.enums.x_amz_target_aws_parallel_computing_service_listcomputenodegroups_api import (
    XAmzTargetAwsParallelComputingServiceListcomputenodegroupsApiOrStr,
)
from ..server.server import Server


class Listcomputenodegroups:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListcomputenodegroupsWithRawResponse(client, server, auth)

    def list_compute_node_groups(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceListcomputenodegroupsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of all compute node groups associated with a cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_compute_node_groups(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ListcomputenodegroupsWithRawResponse:
        return self._with_raw_response


class AsyncListcomputenodegroups:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListcomputenodegroupsWithRawResponse(client, server, auth)

    async def list_compute_node_groups(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceListcomputenodegroupsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of all compute node groups associated with a cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_compute_node_groups(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncListcomputenodegroupsWithRawResponse:
        return self._with_raw_response


class ListcomputenodegroupsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_compute_node_groups(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceListcomputenodegroupsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListComputeNodeGroupsErrorBody]:
        """Returns a list of all compute node groups associated with a cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListComputeNodeGroups"),
            headers=[
                param[XAmzTargetAwsParallelComputingServiceListcomputenodegroupsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_compute_node_groups_error_mapper,
            request_options=request_options,
        )


class AsyncListcomputenodegroupsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_compute_node_groups(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceListcomputenodegroupsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListComputeNodeGroupsErrorBody]:
        """Returns a list of all compute node groups associated with a cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListComputeNodeGroups"),
            headers=[
                param[XAmzTargetAwsParallelComputingServiceListcomputenodegroupsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_compute_node_groups_error_mapper,
            request_options=request_options,
        )
