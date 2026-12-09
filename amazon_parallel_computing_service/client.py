from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.createcluster import Createcluster
from .apis.createcomputenodegroup import Createcomputenodegroup
from .apis.createqueue import Createqueue
from .apis.deletecluster import Deletecluster
from .apis.deletecomputenodegroup import Deletecomputenodegroup
from .apis.deletequeue import Deletequeue
from .apis.getcluster import Getcluster
from .apis.getcomputenodegroup import Getcomputenodegroup
from .apis.getqueue import Getqueue
from .apis.list_tags_for_resource import ListTagsForResource
from .apis.listclusters import Listclusters
from .apis.listcomputenodegroups import Listcomputenodegroups
from .apis.listqueues import Listqueues
from .apis.registercomputenodegroupinstance import Registercomputenodegroupinstance
from .apis.tag_resource import TagResource
from .apis.untag_resource import UntagResource
from .apis.updatecluster import Updatecluster
from .apis.updatecomputenodegroup import Updatecomputenodegroup
from .apis.updatequeue import Updatequeue
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonParallelComputingServiceClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)


class AmazonParallelComputingServiceClient(BaseAmazonParallelComputingServiceClient[RawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def createcluster(self) -> Createcluster:
        return Createcluster(self._raw_client, self._server, self._auth)

    @cached_property
    def createcomputenodegroup(self) -> Createcomputenodegroup:
        return Createcomputenodegroup(self._raw_client, self._server, self._auth)

    @cached_property
    def createqueue(self) -> Createqueue:
        return Createqueue(self._raw_client, self._server, self._auth)

    @cached_property
    def deletecluster(self) -> Deletecluster:
        return Deletecluster(self._raw_client, self._server, self._auth)

    @cached_property
    def deletecomputenodegroup(self) -> Deletecomputenodegroup:
        return Deletecomputenodegroup(self._raw_client, self._server, self._auth)

    @cached_property
    def deletequeue(self) -> Deletequeue:
        return Deletequeue(self._raw_client, self._server, self._auth)

    @cached_property
    def getcluster(self) -> Getcluster:
        return Getcluster(self._raw_client, self._server, self._auth)

    @cached_property
    def getcomputenodegroup(self) -> Getcomputenodegroup:
        return Getcomputenodegroup(self._raw_client, self._server, self._auth)

    @cached_property
    def getqueue(self) -> Getqueue:
        return Getqueue(self._raw_client, self._server, self._auth)

    @cached_property
    def list_tags_for_resource(self) -> ListTagsForResource:
        return ListTagsForResource(self._raw_client, self._server, self._auth)

    @cached_property
    def listclusters(self) -> Listclusters:
        return Listclusters(self._raw_client, self._server, self._auth)

    @cached_property
    def listcomputenodegroups(self) -> Listcomputenodegroups:
        return Listcomputenodegroups(self._raw_client, self._server, self._auth)

    @cached_property
    def listqueues(self) -> Listqueues:
        return Listqueues(self._raw_client, self._server, self._auth)

    @cached_property
    def registercomputenodegroupinstance(self) -> Registercomputenodegroupinstance:
        return Registercomputenodegroupinstance(self._raw_client, self._server, self._auth)

    @cached_property
    def tag_resource(self) -> TagResource:
        return TagResource(self._raw_client, self._server, self._auth)

    @cached_property
    def untag_resource(self) -> UntagResource:
        return UntagResource(self._raw_client, self._server, self._auth)

    @cached_property
    def updatecluster(self) -> Updatecluster:
        return Updatecluster(self._raw_client, self._server, self._auth)

    @cached_property
    def updatecomputenodegroup(self) -> Updatecomputenodegroup:
        return Updatecomputenodegroup(self._raw_client, self._server, self._auth)

    @cached_property
    def updatequeue(self) -> Updatequeue:
        return Updatequeue(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonParallelComputingServiceClient
