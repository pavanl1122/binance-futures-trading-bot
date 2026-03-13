"""
Input validators for trading bot CLI arguments.

Each function raises ValueError with a descriptive message on failure.
"""

VALID_SIDES = ("BUY", "SELL")
VALID_ORDER_TYPES = ("MARKET", "LIMIT", "STOP_LIMIT")


def validate_symbol(symbol: str) -> str:
    """Validate and normalise a trading symbol (e.g. BTCUSDT)."""
    if not symbol or not symbol.strip():
        raise ValueError("Symbol must not be empty.")
    symbol = symbol.strip().upper()
    if not symbol.isalnum():
        raise ValueError(f"Symbol must be alphanumeric, got: '{symbol}'")
    return symbol


def validate_side(side: str) -> str:
    """Validate order side (BUY or SELL)."""
    if not side:
        raise ValueError("Side must not be empty.")
    side = side.strip().upper()
    if side not in VALID_SIDES:
        raise ValueError(f"Invalid side '{side}'. Must be one of: {VALID_SIDES}")
    return side


def validate_order_type(order_type: str) -> str:
    """Validate order type (MARKET, LIMIT, or STOP_LIMIT)."""
    if not order_type:
        raise ValueError("Order type must not be empty.")
    order_type = order_type.strip().upper()
    if order_type not in VALID_ORDER_TYPES:
        raise ValueError(
            f"Invalid order type '{order_type}'. Must be one of: {VALID_ORDER_TYPES}"
        )
    return order_type


def validate_quantity(quantity: str | float) -> float:
    """Validate that quantity is a positive number."""
    try:
        qty = float(quantity)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"Quantity must be a number, got: '{quantity}'") from exc
    if qty <= 0:
        raise ValueError(f"Quantity must be positive, got: {qty}")
    return qty


def validate_price(price: str | float | None, order_type: str) -> float | None:
    """
    Validate price. Required and must be positive for LIMIT and STOP_LIMIT orders.
    Ignored for MARKET orders.
    """
    if order_type in ("LIMIT", "STOP_LIMIT"):
        if price is None:
            raise ValueError(f"Price is required for {order_type} orders.")
        try:
            p = float(price)
        except (TypeError, ValueError) as exc:
            raise ValueError(f"Price must be a number, got: '{price}'") from exc
        if p <= 0:
            raise ValueError(f"Price must be positive, got: {p}")
        return p
    return None  # price not needed for MARKET


def validate_stop_price(stop_price: str | float | None, order_type: str) -> float | None:
    """
    Validate stop price. Required and must be positive for STOP_LIMIT orders.
    Ignored for other order types.
    """
    if order_type == "STOP_LIMIT":
        if stop_price is None:
            raise ValueError("Stop price is required for STOP_LIMIT orders.")
        try:
            sp = float(stop_price)
        except (TypeError, ValueError) as exc:
            raise ValueError(f"Stop price must be a number, got: '{stop_price}'") from exc
        if sp <= 0:
            raise ValueError(f"Stop price must be positive, got: {sp}")
        return sp
    return None
