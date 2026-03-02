import argparse
from bot.client import get_client
from bot.orders import place_market_order, place_limit_order
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)
from bot.logging_config import setup_logger

logger = setup_logger()

def main():
    parser = argparse.ArgumentParser(
        description="Binance Futures Demo Trading Bot",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter
    )

    parser.add_argument("--symbol", help="Trading symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", choices=["BUY", "SELL"], help="Order side")
    parser.add_argument("--type", choices=["MARKET", "LIMIT"], help="Order type")
    parser.add_argument("--quantity", type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Price (required for LIMIT orders)")

    args = parser.parse_args()

    try:
        print("Welcome to the Binance Futures Demo Trading Bot")
        print("---------------------------------------------")
        if not args.symbol:
            args.symbol = input("Enter symbol (e.g., BTCUSDT): ").strip().upper()
            validate_symbol(args.symbol)

        if not args.side:
            args.side = input("Enter side (BUY/SELL): ").strip().upper()
            validate_side(args.side)

        if not args.type:
            args.type = input("Enter order type (MARKET/LIMIT): ").strip().upper()
            validate_order_type(args.type)

        if not args.quantity:
            args.quantity = float(input("Enter quantity: ").strip())
            validate_quantity(args.quantity)

        if args.type == "LIMIT" and not args.price:
            args.price = float(input("Enter limit price: ").strip())
            validate_price(args.price, args.type)


        validate_symbol(args.symbol)
        validate_side(args.side)
        validate_order_type(args.type)
        validate_quantity(args.quantity)
        validate_price(args.price, args.type)


        print("\nReview Order")
        print("------------")
        print(f"Symbol   : {args.symbol}")
        print(f"Side     : {args.side}")
        print(f"Type     : {args.type}")
        print(f"Quantity : {args.quantity}")
        if args.type == "LIMIT":
            print(f"Price    : {args.price}")

        confirm = input("\nProceed with order? (y/n): ").strip().lower()
        if confirm != "y":
            print("Order cancelled by user.")
            if args.type == "LIMIT":
                logger.info(f"Order cancelled: {args.symbol} {args.side} {args.quantity} @ {args.price}")
            else:
                logger.info(f"Order cancelled: {args.symbol} {args.side} {args.quantity}")
            return

        client = get_client()


        if args.type == "MARKET":
            response = place_market_order(
                client,
                args.symbol,
                args.side,
                args.quantity
            )
        else:
            response = place_limit_order(
                client,
                args.symbol,
                args.side,
                args.quantity,
                args.price
            )


        print("\nOrder Response")
        print("--------------")
        print(f"Order ID         : {response.get('orderId')}")
        print(f"Status           : {response.get('status')}")
        print(f"Executed Quantity: {response.get('executedQty')}")

        avg_price = response.get("avgPrice")
        if avg_price and float(avg_price) > 0:
            print(f"Average Price    : {avg_price}")
        else:
            print("Average Price    : Not available yet")

        print("\nOrder submitted successfully.")

    except Exception as e:
        print("\nOrder Failed")
        print("------------")
        print(f"Reason: {str(e)}")


if __name__ == "__main__":
    main()