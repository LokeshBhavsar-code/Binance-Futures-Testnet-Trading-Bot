from trading_bot.client import BinanceFuturesClient
from trading_bot.validators import (
    validate_price,
    validate_quantity,
    validate_side,
    validate_symbol,
)


class OrderService:
    def __init__(self):
        self.client = BinanceFuturesClient()

    def market_order(self, symbol: str, side: str, quantity: float):
        validate_symbol(symbol)
        side = validate_side(side)
        quantity = validate_quantity(quantity)

        return self.client.place_order(
            symbol=symbol,
            side=side,
            order_type="MARKET",
            quantity=quantity,
        )

    def limit_order(self, symbol: str, side: str, quantity: float, price: float):
        validate_symbol(symbol)
        side = validate_side(side)
        quantity = validate_quantity(quantity)
        price = validate_price(price, "LIMIT")

        return self.client.place_order(
            symbol=symbol,
            side=side,
            order_type="LIMIT",
            quantity=quantity,
            price=price,
        )
