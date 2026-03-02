from bot.logging_config import setup_logger

logger = setup_logger()

def validate_symbol(symbol):
    if not symbol.endswith("USDT"):
        logger.error("Only USDT-M futures symbols allowed (e.g., BTCUSDT)")
        raise ValueError("Only USDT-M futures symbols allowed (e.g., BTCUSDT)")

def validate_side(side):
    if side not in ["BUY", "SELL"]:
        logger.error("Side must be BUY or SELL")
        raise ValueError("Side must be BUY or SELL")

def validate_order_type(order_type):
    if order_type not in ["MARKET", "LIMIT"]:
        logger.error("Order type must be MARKET or LIMIT")
        raise ValueError("Order type must be MARKET or LIMIT")

def validate_quantity(quantity):
    if quantity <= 0:
        logger.error("Quantity must be greater than zero")
        raise ValueError("Quantity must be greater than zero")

def validate_price(price, order_type):
    if order_type == "LIMIT" and (price is None or price <= 0):
        logger.error("Price must be provided for LIMIT orders")
        raise ValueError("Price must be provided for LIMIT orders")