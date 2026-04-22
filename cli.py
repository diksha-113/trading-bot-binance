import argparse
from client import BinanceClient
from orders import execute_order

API_KEY = "YOUR_API_KEY"
API_SECRET = "YOUR_SECRET_KEY"

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--qty", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    client = BinanceClient(API_KEY, API_SECRET)

    execute_order(
        client,
        args.symbol,
        args.side,
        args.type,
        args.qty,
        args.price
    )

if __name__ == "__main__":
    main()

    