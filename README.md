# Binance Futures Testnet Trading Bot

A Python CLI application to place **Market**, **Limit**, and **Stop-Limit** orders on the Binance Futures Testnet (USDT-M).

## Project Structure

```
Assignment_1/
├── bot/
│   ├── __init__.py          # Package init with public API exports
│   ├── client.py            # Binance client wrapper (testnet)
│   ├── orders.py            # Order placement logic
│   ├── validators.py        # Input validation
│   └── logging_config.py    # Logging setup (console + file)
├── cli.py                   # CLI entry point (argparse)
├── requirements.txt
├── README.md
└── trading_bot.log          # Generated on first run
```

## Setup

### Prerequisites
- Python 3.10+
- A Binance Futures Testnet account with API credentials

### Installation

```bash
# 1. Clone the repository
git clone <repo-url>
cd Assignment_1

# 2. (Optional) Create a virtual environment
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt
```

### Configuration (Optional)

API keys are embedded for testnet convenience. To override, set environment variables:
```bash
export BINANCE_TESTNET_API_KEY="your_key"
export BINANCE_TESTNET_API_SECRET="your_secret"
```

## How to Run

### Place a MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002
```

### Place a LIMIT Order

```bash
python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.1 --price 5000
```

### Place a STOP-LIMIT Order (Bonus)

```bash
python cli.py --symbol BTCUSDT --side SELL --type STOP_LIMIT --quantity 0.002 --price 80000 --stop-price 81000
```

### CLI Arguments

| Argument       | Required | Description                                       |
|----------------|----------|---------------------------------------------------|
| `--symbol`     | Yes      | Trading pair (e.g. `BTCUSDT`)                     |
| `--side`       | Yes      | `BUY` or `SELL`                                   |
| `--type`       | Yes      | `MARKET`, `LIMIT`, or `STOP_LIMIT`                |
| `--quantity`   | Yes      | Order quantity                                    |
| `--price`      | No*      | Limit price (* required for LIMIT & STOP_LIMIT)   |
| `--stop-price` | No*      | Trigger price (* required for STOP_LIMIT)          |

## Sample Output

### Successful MARKET Order

```
==================================================
  ORDER REQUEST SUMMARY
==================================================
  Symbol     : BTCUSDT
  Side       : BUY
  Type       : MARKET
  Quantity   : 0.002
==================================================

==================================================
  ✅ ORDER PLACED SUCCESSFULLY
==================================================
  orderId       : 12788852296
  symbol        : BTCUSDT
  side          : BUY
  type          : MARKET
  status        : NEW
  origQty       : 0.002
  executedQty   : 0.000
  avgPrice      : 0.00
  price         : 0.00
  stopPrice     : N/A
==================================================

✅ Order completed successfully!
```

### Validation Error

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.002
```
```
❌ Input validation error: Price is required for LIMIT orders.
```

## Logging

All API requests, responses, and errors are logged to `trading_bot.log` with timestamps.

- **File log** (`trading_bot.log`): DEBUG level — captures full request params and raw API responses
- **Console**: WARNING level only — keeps the terminal clean; the CLI handles user-facing output via `print()`

### Sample Log Entry

```
2026-03-13 19:19:13 | INFO     | trading_bot.orders | Placing BUY MARKET order for 0.002 BTCUSDT ...
2026-03-13 19:19:13 | DEBUG    | trading_bot.orders | Request params: {'symbol': 'BTCUSDT', 'side': 'BUY', 'quantity': 0.002, 'type': 'MARKET'}
2026-03-13 19:19:14 | DEBUG    | trading_bot.orders | Raw API response: {'orderId': 12788852296, 'symbol': 'BTCUSDT', 'status': 'NEW', ...}
2026-03-13 19:19:14 | INFO     | trading_bot.orders | Order placed — ID: 12788852296 | Status: NEW | Executed Qty: 0.000
```

## Assumptions

- API keys are embedded as defaults for testnet convenience (overridable via env vars). **Not for production.**
- The bot targets **Binance Futures Testnet** only (`https://testnet.binancefuture.com`).
- `python-binance` library is used for API interaction.
- `timeInForce` defaults to `GTC` (Good-Till-Cancel) for Limit / Stop-Limit orders.
- Quantities and prices must comply with Binance exchange filters (e.g. min notional of 100 USDT).
