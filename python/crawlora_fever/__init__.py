"""Typed Fever client for the Crawlora hosted API."""

from .platform import FeverClient, AsyncFeverClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = FeverClient
AsyncClient = AsyncFeverClient
__version__ = '0.2.0'
DISPLAY_NAME = 'Fever'
PLATFORM = 'fever'
CONTRACT_REVISION = 'sha256:7b0856d741e6e80d9892a498861f9e693bcdd6f5c2e79fd0a12dc9decb9affdb'

__all__ = [
    "FeverClient", "AsyncFeverClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
