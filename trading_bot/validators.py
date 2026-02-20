def validate_symbol(symbol: str):
    if not symbol or not isinstance(symbol, str):
        raise ValueError("Symbol must be a non-empty string (e.g., BTCUSDT)")


def validate_side(side: str):
    side = side.upper()
    if side not in ("BUY", "SELL"):
        raise ValueError("Side must be BUY or SELL")
    return side


def validate_order_type(order_type: str):
    order_type = order_type.upper()
    if order_type not in ("MARKET", "LIMIT"):
        raise ValueError("Order type must be MARKET or LIMIT")
    return order_type


def validate_quantity(quantity: float):
    try:
        qty = float(quantity)
    except Exception:
        raise ValueError("Quantity must be a number")

    if qty <= 0:
        raise ValueError("Quantity must be greater than zero")

    return qty


def validate_price(price, order_type: str):
    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders")

        try:
            p = float(price)
        except Exception:
            raise ValueError("Price must be a number")

        if p <= 0:
            raise ValueError("Price must be greater than zero")

        return p

    return None