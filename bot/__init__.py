"""
bot — Binance Futures Testnet trading bot core package.

Modules:
    client          Authenticated Binance client factory.
    orders          Order placement and response parsing.
    validators      CLI input validation helpers.
    logging_config  Dual-handler logging setup.
"""

from bot.client import get_client
from bot.orders import place_order
from bot.logging_config import setup_logging

__all__ = ["get_client", "place_order", "setup_logging"]
