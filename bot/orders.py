"""
Order placement logic for Binance Futures Testnet.

Provides a single `place_order` function that dispatches to the correct
Binance API call based on order type, and returns a standardised result dict.
"""

import logging
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException

logger = logging.getLogger("trading_bot.orders")


def place_order(
    client: Client,
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float | None = None,
    stop_price: float | None = None,
) -> dict:
    """
    Place an order on Binance Futures Testnet.

    Args:
        client:     Authenticated binance.Client instance.
        symbol:     Trading pair, e.g. "BTCUSDT".
        side:       "BUY" or "SELL".
        order_type: "MARKET", "LIMIT", or "STOP_LIMIT".
        quantity:   Order quantity.
        price:      Limit price (required for LIMIT / STOP_LIMIT).
        stop_price: Trigger price (required for STOP_LIMIT).

    Returns:
        dict with keys: orderId, symbol, side, type, status,
                        executedQty, avgPrice, origQty.

    Raises:
        BinanceAPIException:     On API-level errors.
        BinanceRequestException: On network-level errors.
        Exception:               On any unexpected error.
    """
    # Build the common params
    params: dict = {
        "symbol": symbol,
        "side": side,
        "quantity": quantity,
    }

    if order_type == "MARKET":
        params["type"] = "MARKET"
    elif order_type == "LIMIT":
        params["type"] = "LIMIT"
        params["price"] = price
        params["timeInForce"] = "GTC"  # Good-Till-Cancel
    elif order_type == "STOP_LIMIT":
        params["type"] = "STOP"
        params["price"] = price
        params["stopPrice"] = stop_price
        params["timeInForce"] = "GTC"

    logger.info("Placing %s %s order for %s %s ...", side, order_type, quantity, symbol)
    logger.debug("Request params: %s", params)

    try:
        response = client.futures_create_order(**params)
        logger.debug("Raw API response: %s", response)

        result = _parse_response(response, order_type)
        logger.info(
            "Order placed — ID: %s | Status: %s | Executed Qty: %s",
            result["orderId"],
            result["status"],
            result["executedQty"],
        )
        return result

    except BinanceAPIException as exc:
        logger.error("Binance API error [%s]: %s", exc.code, exc.message)
        raise
    except BinanceRequestException as exc:
        logger.error("Binance request/network error: %s", exc)
        raise
    except Exception as exc:
        logger.error("Unexpected error placing order: %s", exc)
        raise


def _parse_response(response: dict, order_type: str) -> dict:
    """Extract the key fields from the raw Binance order response."""
    return {
        "orderId": response.get("orderId"),
        "symbol": response.get("symbol"),
        "side": response.get("side"),
        "type": response.get("type"),
        "status": response.get("status"),
        "origQty": response.get("origQty"),
        "executedQty": response.get("executedQty"),
        "avgPrice": response.get("avgPrice", "N/A"),
        "price": response.get("price", "N/A"),
        "stopPrice": response.get("stopPrice", "N/A") if order_type == "STOP_LIMIT" else "N/A",
    }
