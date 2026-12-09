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
from ..errors.create_compute_node_group_error import (
    CreateComputeNodeGroupErrorBody,
    create_compute_node_group_error_mapper,
)
from ..models.enums.x_amz_target_aws_parallel_computing_service_createcomputenodegroup_api import (
    XAmzTargetAwsParallelComputingServiceCreatecomputenodegroupApiOrStr,
)
from ..server.server import Server


class Createcomputenodegroup:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CreatecomputenodegroupWithRawResponse(client, server, auth)

    def create_compute_node_group(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceCreatecomputenodegroupApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a managed set of compute nodes. You associate a compute node group with a cluster through 1 or more
        PCS queues or as part of the login fleet. A compute node group includes the definition of the compute properties
        and lifecycle management. PCS uses the information you provide to this API action to launch compute nodes in
        your account. You can only specify subnets in the same Amazon VPC as your cluster. You receive billing charges
        for the compute nodes that PCS launches in your account. You can configure common instance settings, such as the
        AMI, security groups, and SSH key pair, directly on the compute node group, or you can provide a custom EC2
        launch template. To use a launch template that PCS manages, set launchTemplateMode to MANAGED and don't provide
        customLaunchTemplate. In this case, you must specify amiId and securityGroupIds. For more information, see
        Configuring instance settings for compute node groups in PCS in the PCS User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_compute_node_group(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> CreatecomputenodegroupWithRawResponse:
        return self._with_raw_response


class AsyncCreatecomputenodegroup:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCreatecomputenodegroupWithRawResponse(client, server, auth)

    async def create_compute_node_group(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceCreatecomputenodegroupApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a managed set of compute nodes. You associate a compute node group with a cluster through 1 or more
        PCS queues or as part of the login fleet. A compute node group includes the definition of the compute properties
        and lifecycle management. PCS uses the information you provide to this API action to launch compute nodes in
        your account. You can only specify subnets in the same Amazon VPC as your cluster. You receive billing charges
        for the compute nodes that PCS launches in your account. You can configure common instance settings, such as the
        AMI, security groups, and SSH key pair, directly on the compute node group, or you can provide a custom EC2
        launch template. To use a launch template that PCS manages, set launchTemplateMode to MANAGED and don't provide
        customLaunchTemplate. In this case, you must specify amiId and securityGroupIds. For more information, see
        Configuring instance settings for compute node groups in PCS in the PCS User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_compute_node_group(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncCreatecomputenodegroupWithRawResponse:
        return self._with_raw_response


class CreatecomputenodegroupWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_compute_node_group(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceCreatecomputenodegroupApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateComputeNodeGroupErrorBody]:
        """Creates a managed set of compute nodes. You associate a compute node group with a cluster through 1 or more
        PCS queues or as part of the login fleet. A compute node group includes the definition of the compute properties
        and lifecycle management. PCS uses the information you provide to this API action to launch compute nodes in
        your account. You can only specify subnets in the same Amazon VPC as your cluster. You receive billing charges
        for the compute nodes that PCS launches in your account. You can configure common instance settings, such as the
        AMI, security groups, and SSH key pair, directly on the compute node group, or you can provide a custom EC2
        launch template. To use a launch template that PCS manages, set launchTemplateMode to MANAGED and don't provide
        customLaunchTemplate. In this case, you must specify amiId and securityGroupIds. For more information, see
        Configuring instance settings for compute node groups in PCS in the PCS User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateComputeNodeGroup"),
            headers=[
                param[XAmzTargetAwsParallelComputingServiceCreatecomputenodegroupApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_compute_node_group_error_mapper,
            request_options=request_options,
        )


class AsyncCreatecomputenodegroupWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_compute_node_group(
        self,
        x_amz_target: XAmzTargetAwsParallelComputingServiceCreatecomputenodegroupApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateComputeNodeGroupErrorBody]:
        """Creates a managed set of compute nodes. You associate a compute node group with a cluster through 1 or more
        PCS queues or as part of the login fleet. A compute node group includes the definition of the compute properties
        and lifecycle management. PCS uses the information you provide to this API action to launch compute nodes in
        your account. You can only specify subnets in the same Amazon VPC as your cluster. You receive billing charges
        for the compute nodes that PCS launches in your account. You can configure common instance settings, such as the
        AMI, security groups, and SSH key pair, directly on the compute node group, or you can provide a custom EC2
        launch template. To use a launch template that PCS manages, set launchTemplateMode to MANAGED and don't provide
        customLaunchTemplate. In this case, you must specify amiId and securityGroupIds. For more information, see
        Configuring instance settings for compute node groups in PCS in the PCS User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateComputeNodeGroup"),
            headers=[
                param[XAmzTargetAwsParallelComputingServiceCreatecomputenodegroupApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_compute_node_group_error_mapper,
            request_options=request_options,
        )
