import os
from pathlib import Path

from binance.client import Client
from dotenv import load_dotenv
from loguru import logger


class BinanceFuturesClient:
    def __init__(self):
        # Load .env from project root (../.env relative to this file)
        env_path = Path(__file__).resolve().parent.parent / ".env"
        load_dotenv(dotenv_path=env_path)

        self.api_key = os.getenv("API_KEY")
        self.api_secret = os.getenv("API_SECRET")

        if not self.api_key or not self.api_secret:
            raise ValueError("API_KEY or API_SECRET not found in .env file")

        # Initialize Binance Client
        self.client = Client(self.api_key, self.api_secret)

        # IMPORTANT: Point to Futures Testnet
        self.client.FUTURES_URL = "https://testnet.binancefuture.com"

        logger.info("Binance Futures Testnet client initialized")

    def get_account_balance(self):
        """
        Simple connectivity check
        """
        try:
            balance = self.client.futures_account_balance()
            logger.info("Fetched futures account balance")
            return balance
        except Exception as e:
            logger.error(f"Error fetching balance: {e}")
            raise

    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: float | None = None,
    ):
        """
        Generic order placement
        """
        try:
            params = {
                "symbol": symbol,
                "side": side,
                "type": order_type,
                "quantity": quantity,
            }

            if order_type == "LIMIT":
                params["price"] = price
                params["timeInForce"] = "GTC"

            logger.info(f"Placing order: {params}")

            order = self.client.futures_create_order(**params)

            logger.info(f"Order response: {order}")

            return order

        except Exception as e:
            logger.error(f"Order failed: {e}")
            raise


if __name__ == "__main__":
    client = BinanceFuturesClient()
    balance = client.get_account_balance()
    print(balance)
