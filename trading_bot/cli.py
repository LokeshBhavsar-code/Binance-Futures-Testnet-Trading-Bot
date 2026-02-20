import typer
from loguru import logger

from trading_bot.orders import OrderService
from trading_bot.validators import (
    validate_order_type,
    validate_price,
    validate_quantity,
    validate_side,
    validate_symbol,
)

app = typer.Typer()
order_service = OrderService()


@app.command()
def trade(
    symbol: str = typer.Option(..., help="Trading symbol, e.g. BTCUSDT"),
    side: str = typer.Option(..., help="BUY or SELL"),
    order_type: str = typer.Option(..., help="MARKET or LIMIT"),
    quantity: float = typer.Option(..., help="Order quantity"),
    price: float = typer.Option(None, help="Price (required for LIMIT orders)"),
):
    """
    Place a trade on Binance Futures Testnet.
    """
    try:
        validate_symbol(symbol)
        side = validate_side(side)
        order_type = validate_order_type(order_type)
        quantity = validate_quantity(quantity)
        price = validate_price(price, order_type)

        print("\n=== Order Request Summary ===")
        print(f"Symbol: {symbol}")
        print(f"Side: {side}")
        print(f"Type: {order_type}")
        print(f"Quantity: {quantity}")
        if price:
            print(f"Price: {price}")

        if order_type == "MARKET":
            result = order_service.market_order(symbol, side, quantity)
        else:
            result = order_service.limit_order(symbol, side, quantity, price)

        print("\n=== Order Response ===")
        print(f"Order ID: {result.get('orderId')}")
        print(f"Status: {result.get('status')}")
        print(f"Executed Qty: {result.get('executedQty')}")
        print(f"Avg Price: {result.get('avgPrice')}")
        print("\nOrder placed successfully")
    except Exception as e:
        logger.error(e)
        print(f"\nError: {e}")


if __name__ == "__main__":
    app()
