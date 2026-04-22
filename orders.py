from logger import get_logger

logger = get_logger()

def execute_order(client, symbol, side, type_, qty, price):
    try:
        logger.info(f"Placing {type_} order: {symbol}")

        #validation before call API
        if type_ == "LIMIT" and price is not None:
            if price <= 0:
                raise ValueError("Price must be greater than 0")

            
            if side == "SELL" and price < 70000:
                print("Warning: SELL price may be below market")

        response = client.place_order(symbol, side, type_, qty, price)

        logger.info(f"Response: {response}")

        print("\nORDER DETAILS:")
        print(f"Symbol: {symbol}")
        print(f"Side: {side}")
        print(f"Type: {type_}")
        print(f"Quantity: {qty}")
        print(f"Price: {price}")

        print("\nORDER RESPONSE:")

        #failure handling
        if "code" in response:
            print("FAILED:", response["msg"])
        else:
            print("Order ID:", response.get("orderId"))
            print("Status:", response.get("status"))
            print("Executed Qty:", response.get("executedQty"))
            print("Avg Price:", response.get("avgPrice"))

            print("\nSUCCESS: Order placed successfully")

    except Exception as e:
        logger.error(str(e))
        print("ERROR:", e)