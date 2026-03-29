import logging
from bot.client import get_client

client = get_client()

def place_order(symbol, side, order_type, quantity=None, price=None):
    try:
        # AUTO quantity calculation (if not provided)
        if quantity is None:
            mark_price = float(client.futures_mark_price(symbol=symbol)["markPrice"])
            min_notional = 100  # Binance minimum
            quantity = round(min_notional / mark_price, 3)

        print(f"\n📤 Order Request:")
        print(f"Symbol: {symbol}, Side: {side}, Type: {order_type}, Qty: {quantity}, Price: {price}")

        # MARKET ORDER
        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

        # LIMIT ORDER
        elif order_type == "LIMIT":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        else:
            raise ValueError("Invalid order type")

        print("\n✅ Order Placed!")
        print(f"Order ID: {order['orderId']}")

        return order

    except Exception as e:
        print(f"\n❌ Error: {e}")
        return None


# CHECK ORDER STATUS
def check_order(symbol, order_id):
    try:
        order = client.futures_get_order(
            symbol=symbol,
            orderId=order_id
        )
        return order
    except Exception as e:
        print(f"\n❌ Error checking order: {e}")
        return None