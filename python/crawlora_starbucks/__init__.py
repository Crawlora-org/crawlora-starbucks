"""Typed Starbucks client for the Crawlora hosted API."""

from .platform import StarbucksClient, AsyncStarbucksClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = StarbucksClient
AsyncClient = AsyncStarbucksClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Starbucks'
PLATFORM = 'starbucks'
CONTRACT_REVISION = 'sha256:d63dc97a46bbabd9a6b2bd34bff0ab946e032ac3dc022a4ec66593e5621b2dae'

__all__ = [
    "StarbucksClient", "AsyncStarbucksClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
