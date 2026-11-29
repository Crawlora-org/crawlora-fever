"""Typed Fever client for the Crawlora hosted API."""

from .platform import FeverClient, AsyncFeverClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = FeverClient
AsyncClient = AsyncFeverClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Fever'
PLATFORM = 'fever'
CONTRACT_REVISION = 'sha256:1bd4a5a5016d82f4e03982650091822d9fd32cb21ffb925df507fba88b609922'

__all__ = [
    "FeverClient", "AsyncFeverClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
