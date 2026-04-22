import requests
import time
import hmac
import hashlib

BASE_URL = "https://testnet.binancefuture.com"

class BinanceClient:
    def __init__(self, key, secret):
        self.key = key
        self.secret = secret

    def get_server_time(self):
        url = BASE_URL + "/fapi/v1/time"
        return requests.get(url).json()['serverTime']

    def sign(self, params):
        query = "&".join([f"{k}={v}" for k, v in params.items()])
        return hmac.new(
            self.secret.encode(),
            query.encode(),
            hashlib.sha256
        ).hexdigest()

    def place_order(self, symbol, side, type_, qty, price=None):
        url = BASE_URL + "/fapi/v1/order"

        params = {
            "symbol": symbol,
            "side": side,
            "type": type_,
            "quantity": qty,
            "timestamp": self.get_server_time()
        }

        if type_ == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        params["signature"] = self.sign(params)

        headers = {"X-MBX-APIKEY": self.key}

        response = requests.post(url, params=params, headers=headers)
        return response.json()