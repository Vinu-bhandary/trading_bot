from bot.logging_config import setup_logger

logger = setup_logger()

def place_market_order(client, symbol, side, quantity):
    try:
        logger.info(f"Placing MARKET order: {symbol} {side} {quantity}")

        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        logger.info(f"Order Response: {response}")
        return response

    except Exception as e:
        logger.error(f"Market order failed: {str(e)}")
        raise


def place_limit_order(client, symbol, side, quantity, price):
    try:
        logger.info(f"Placing LIMIT order: {symbol} {side} {quantity} @ {price}")

        response = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )

        logger.info(f"Order Response: {response}")
        return response

    except Exception as e:
        logger.error(f"Limit order failed: {str(e)}")
        raise