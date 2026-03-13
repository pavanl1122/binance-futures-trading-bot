#!/usr/bin/env python3
"""
CLI entry point for the Binance Futures Testnet Trading Bot.

Usage examples:
    python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
    python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.01 --price 5000
    python cli.py --symbol BTCUSDT --side SELL --type STOP_LIMIT --quantity 0.001 --price 80000 --stop-price 81000
"""

import argparse
import sys

from binance.exceptions import BinanceAPIException, BinanceRequestException

from bot.logging_config import setup_logging
from bot.client import get_client
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
    validate_stop_price,
)
from bot.orders import place_order

# ── Initialise logging ─────────────────────────────────────────
logger = setup_logging()


# ── Pretty-print helpers ───────────────────────────────────────
SEPARATOR = "=" * 50


def print_request_summary(symbol, side, order_type, quantity, price, stop_price):
    """Display a formatted summary of the intended order."""
    print(f"\n{SEPARATOR}")
    print("  ORDER REQUEST SUMMARY")
    print(SEPARATOR)
    print(f"  Symbol     : {symbol}")
    print(f"  Side       : {side}")
    print(f"  Type       : {order_type}")
    print(f"  Quantity   : {quantity}")
    if price is not None:
        print(f"  Price      : {price}")
    if stop_price is not None:
        print(f"  Stop Price : {stop_price}")
    print(SEPARATOR)


def print_response_summary(result: dict, success: bool = True):
    """Display a formatted summary of the API response."""
    print(f"\n{SEPARATOR}")
    if success:
        print("  ✅ ORDER PLACED SUCCESSFULLY")
    else:
        print("  ❌ ORDER FAILED")
    print(SEPARATOR)
    for key, value in result.items():
        label = key.ljust(14)
        print(f"  {label}: {value}")
    print(SEPARATOR)


# ── Argument parser ────────────────────────────────────────────
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot — Place orders via CLI.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument(
        "--symbol", required=True, help="Trading pair symbol (e.g. BTCUSDT)"
    )
    parser.add_argument(
        "--side", required=True, help="Order side: BUY or SELL"
    )
    parser.add_argument(
        "--type", required=True, dest="order_type",
        help="Order type: MARKET, LIMIT, or STOP_LIMIT"
    )
    parser.add_argument(
        "--quantity", required=True, help="Order quantity"
    )
    parser.add_argument(
        "--price", default=None,
        help="Limit price (required for LIMIT and STOP_LIMIT orders)"
    )
    parser.add_argument(
        "--stop-price", default=None,
        help="Stop/trigger price (required for STOP_LIMIT orders)"
    )
    return parser


# ── Main ───────────────────────────────────────────────────────
def main():
    parser = build_parser()
    args = parser.parse_args()

    # ── Validate inputs ─────────────────────────────────────────
    try:
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.order_type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type)
        stop_price = validate_stop_price(args.stop_price, order_type)
    except ValueError as exc:
        logger.error("Validation error: %s", exc)
        print(f"\n❌ Input validation error: {exc}")
        sys.exit(1)

    # ── Print request summary ───────────────────────────────────
    print_request_summary(symbol, side, order_type, quantity, price, stop_price)

    # ── Initialise client ───────────────────────────────────────
    client = get_client()

    # ── Place order ─────────────────────────────────────────────
    try:
        result = place_order(
            client=client,
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
            stop_price=stop_price,
        )
        print_response_summary(result, success=True)
        print("\n✅ Order completed successfully!\n")

    except BinanceAPIException as exc:
        logger.error("API error: [%s] %s", exc.code, exc.message)
        print_response_summary(
            {"error_code": exc.code, "message": exc.message}, success=False
        )
        print("\n❌ Order failed due to API error.\n")
        sys.exit(1)

    except BinanceRequestException as exc:
        logger.error("Network error: %s", exc)
        print(f"\n❌ Network error: {exc}\n")
        sys.exit(1)

    except Exception as exc:
        logger.error("Unexpected error: %s", exc)
        print(f"\n❌ Unexpected error: {exc}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
