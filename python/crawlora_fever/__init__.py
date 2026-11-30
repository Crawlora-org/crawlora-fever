"""Typed Fever client for the Crawlora hosted API."""

from .platform import FeverClient, AsyncFeverClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = FeverClient
AsyncClient = AsyncFeverClient
__version__ = '0.3.0'
DISPLAY_NAME = 'Fever'
PLATFORM = 'fever'
CONTRACT_REVISION = 'sha256:7d37b5ba899bf723bf347fb842ae5c48575d2e5222bdb401998950ff2b28b67e'

__all__ = [
    "FeverClient", "AsyncFeverClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
