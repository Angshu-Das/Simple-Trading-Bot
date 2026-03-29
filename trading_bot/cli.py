import argparse
from bot.orders import place_order, check_order

def main():
    parser = argparse.ArgumentParser(description="Trading Bot CLI")

    parser.add_argument("--symbol", required=True, help="Trading pair (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"], help="Order side")
    parser.add_argument("--order-type", required=True, choices=["MARKET", "LIMIT"], help="Order type")
    parser.add_argument("--quantity", type=float, help="Quantity (optional)")
    parser.add_argument("--price", type=float, help="Price (required for LIMIT orders)")

    args = parser.parse_args()

    # 🚀 Place Order
    order = place_order(
        symbol=args.symbol,
        side=args.side,
        order_type=args.order_type,
        quantity=args.quantity,
        price=args.price
    )

    # ❌ If order failed
    if order is None:
        return

    # 🔍 Check Status
    print("\n🔍 Checking Order Status...")

    status = check_order(args.symbol, order['orderId'])

    if status:
        print("\n📊 Final Status:")
        print(f"Status: {status['status']}")
        print(f"Executed Qty: {status['executedQty']}")

if __name__ == "__main__":
    main()