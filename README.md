# Trading Bot – Binance Futures Testnet

## Overview
This is a Python-based CLI trading bot that places MARKET and LIMIT orders on Binance Futures Testnet using REST APIs.

## Features
- Place MARKET and LIMIT orders
- Supports BUY and SELL operations
- CLI-based input using argparse
- Structured code (client, orders, validators)
- Logging of API requests, responses, and errors
- Error handling and input validation

## Setup
1. Clone or download the project
2. Install dependencies:
   pip install -r requirements.txt
3. Add your API keys in cli.py:
   API_KEY = "your_api_key"
   API_SECRET = "your_secret_key"

## Usage

### MARKET Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.01

### LIMIT Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --qty 0.01 --price 80000

## Output
Displays:
- Order request summary
- Order ID
- Status
- Executed Quantity
- Average Price
- Success/Failure message

## Logging
Logs are stored in:
bot.log

Includes:
- Order requests
- API responses
- Error messages (if any)

## Assumptions
- Uses Binance Futures Testnet
- API keys are valid and enabled
- Internet connection is available

## Notes
- API keys are not included for security reasons
- Testnet is used (no real money involved)