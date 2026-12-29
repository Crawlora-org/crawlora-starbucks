"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class StarbucksClient(CrawloraClient):
    """Synchronous Starbucks API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-starbucks-python/0.1.0')
        super().__init__(*args, **kwargs)

    def menu(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('starbucks-menu', params, response_type=response_type, timeout=timeout, headers=headers)

    def nearest_store(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('starbucks-nearest-store', params, response_type=response_type, timeout=timeout, headers=headers)

    def product(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('starbucks-product', params, response_type=response_type, timeout=timeout, headers=headers)

    def nutrition(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('starbucks-nutrition', params, response_type=response_type, timeout=timeout, headers=headers)

    def stores(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('starbucks-stores', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncStarbucksClient(AsyncCrawloraClient):
    """Asynchronous Starbucks API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-starbucks-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def menu(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('starbucks-menu', params, response_type=response_type, timeout=timeout, headers=headers)

    async def nearest_store(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('starbucks-nearest-store', params, response_type=response_type, timeout=timeout, headers=headers)

    async def product(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('starbucks-product', params, response_type=response_type, timeout=timeout, headers=headers)

    async def nutrition(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('starbucks-nutrition', params, response_type=response_type, timeout=timeout, headers=headers)

    async def stores(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('starbucks-stores', params, response_type=response_type, timeout=timeout, headers=headers)
