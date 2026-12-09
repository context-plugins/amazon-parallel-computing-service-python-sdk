from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.createcluster import AsyncCreatecluster
from .apis.createcomputenodegroup import AsyncCreatecomputenodegroup
from .apis.createqueue import AsyncCreatequeue
from .apis.deletecluster import AsyncDeletecluster
from .apis.deletecomputenodegroup import AsyncDeletecomputenodegroup
from .apis.deletequeue import AsyncDeletequeue
from .apis.getcluster import AsyncGetcluster
from .apis.getcomputenodegroup import AsyncGetcomputenodegroup
from .apis.getqueue import AsyncGetqueue
from .apis.list_tags_for_resource import AsyncListTagsForResource
from .apis.listclusters import AsyncListclusters
from .apis.listcomputenodegroups import AsyncListcomputenodegroups
from .apis.listqueues import AsyncListqueues
from .apis.registercomputenodegroupinstance import AsyncRegistercomputenodegroupinstance
from .apis.tag_resource import AsyncTagResource
from .apis.untag_resource import AsyncUntagResource
from .apis.updatecluster import AsyncUpdatecluster
from .apis.updatecomputenodegroup import AsyncUpdatecomputenodegroup
from .apis.updatequeue import AsyncUpdatequeue
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonParallelComputingServiceClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)


class AsyncAmazonParallelComputingServiceClient(BaseAmazonParallelComputingServiceClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonParallelComputingServiceClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_PARALLEL_COMPUTING_SERVICE_SIGV4", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def createcluster(self) -> AsyncCreatecluster:
        return AsyncCreatecluster(self._raw_client, self._server, self._auth)

    @cached_property
    def createcomputenodegroup(self) -> AsyncCreatecomputenodegroup:
        return AsyncCreatecomputenodegroup(self._raw_client, self._server, self._auth)

    @cached_property
    def createqueue(self) -> AsyncCreatequeue:
        return AsyncCreatequeue(self._raw_client, self._server, self._auth)

    @cached_property
    def deletecluster(self) -> AsyncDeletecluster:
        return AsyncDeletecluster(self._raw_client, self._server, self._auth)

    @cached_property
    def deletecomputenodegroup(self) -> AsyncDeletecomputenodegroup:
        return AsyncDeletecomputenodegroup(self._raw_client, self._server, self._auth)

    @cached_property
    def deletequeue(self) -> AsyncDeletequeue:
        return AsyncDeletequeue(self._raw_client, self._server, self._auth)

    @cached_property
    def getcluster(self) -> AsyncGetcluster:
        return AsyncGetcluster(self._raw_client, self._server, self._auth)

    @cached_property
    def getcomputenodegroup(self) -> AsyncGetcomputenodegroup:
        return AsyncGetcomputenodegroup(self._raw_client, self._server, self._auth)

    @cached_property
    def getqueue(self) -> AsyncGetqueue:
        return AsyncGetqueue(self._raw_client, self._server, self._auth)

    @cached_property
    def list_tags_for_resource(self) -> AsyncListTagsForResource:
        return AsyncListTagsForResource(self._raw_client, self._server, self._auth)

    @cached_property
    def listclusters(self) -> AsyncListclusters:
        return AsyncListclusters(self._raw_client, self._server, self._auth)

    @cached_property
    def listcomputenodegroups(self) -> AsyncListcomputenodegroups:
        return AsyncListcomputenodegroups(self._raw_client, self._server, self._auth)

    @cached_property
    def listqueues(self) -> AsyncListqueues:
        return AsyncListqueues(self._raw_client, self._server, self._auth)

    @cached_property
    def registercomputenodegroupinstance(self) -> AsyncRegistercomputenodegroupinstance:
        return AsyncRegistercomputenodegroupinstance(self._raw_client, self._server, self._auth)

    @cached_property
    def tag_resource(self) -> AsyncTagResource:
        return AsyncTagResource(self._raw_client, self._server, self._auth)

    @cached_property
    def untag_resource(self) -> AsyncUntagResource:
        return AsyncUntagResource(self._raw_client, self._server, self._auth)

    @cached_property
    def updatecluster(self) -> AsyncUpdatecluster:
        return AsyncUpdatecluster(self._raw_client, self._server, self._auth)

    @cached_property
    def updatecomputenodegroup(self) -> AsyncUpdatecomputenodegroup:
        return AsyncUpdatecomputenodegroup(self._raw_client, self._server, self._auth)

    @cached_property
    def updatequeue(self) -> AsyncUpdatequeue:
        return AsyncUpdatequeue(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonParallelComputingServiceClient
