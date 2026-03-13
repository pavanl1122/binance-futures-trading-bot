"""
Binance Futures Testnet client wrapper.

Provides a factory function that returns an authenticated
binance.Client pointing at the Futures testnet.
"""

import logging
import os

from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException

logger = logging.getLogger("trading_bot.client")

# ── Testnet credentials ────────────────────────────────────────
# Can be overridden via environment variables for flexibility.
API_KEY = os.environ.get(
    "BINANCE_TESTNET_API_KEY",
    "T4c15wgC724ZfBaPELT54zvnBLiXpJZPWe4zNJJ9nzssjsiiJ9l4a6aomrSxuxA4",
)
API_SECRET = os.environ.get(
    "BINANCE_TESTNET_API_SECRET",
    "3bqTq7NrhLWQqp5XPTsr9bSwmFDWhctXX4v3UTG6Txz3qS2VrcKVVbMKqhUEMCuf",
)
TESTNET_URL = "https://testnet.binancefuture.com"


def get_client() -> Client:
    """
    Create and return an authenticated Binance client configured
    for the Futures testnet.

    Returns:
        binance.client.Client: Authenticated client instance.

    Raises:
        SystemExit: If the client cannot connect to the testnet.
    """
    try:
        client = Client(API_KEY, API_SECRET, testnet=True)
        # Override the futures base URL to match the required testnet endpoint
        client.FUTURES_URL = TESTNET_URL + "/fapi"
        logger.info("Binance Futures Testnet client initialised successfully.")
        logger.debug("Testnet URL: %s", TESTNET_URL)
        return client
    except (BinanceAPIException, BinanceRequestException) as exc:
        logger.error("Failed to initialise Binance client: %s", exc)
        raise SystemExit(f"Could not connect to Binance Testnet: {exc}") from exc
    except Exception as exc:
        logger.error("Unexpected error during client init: %s", exc)
        raise SystemExit(f"Unexpected error: {exc}") from exc
