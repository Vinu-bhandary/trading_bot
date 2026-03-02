# Binance Futures Demo Trading Bot

## Overview

This project implements a simplified trading bot for Binance Futures Demo (USDT-M).  
It supports placing MARKET and LIMIT orders via CLI with structured logging, input validation, and clean architecture.

The application demonstrates:

- Layered project structure
- Secure API credential handling via `.env`
- Structured logging to file
- Exception handling
- Interactive and argument-based CLI usage
- Enhanced CLI UX with confirmation prompts

---

## Features

### Core Functionality

- Place MARKET orders
- Place LIMIT orders
- Support BUY and SELL sides
- Accept user input via CLI arguments or interactive prompts
- Print structured order summaries and responses
- Log API requests, responses, and errors
- Validate inputs before execution

### Bonus Feature

Enhanced CLI UX:

- Interactive fallback when arguments are missing
- Built-in argument validation
- Order review summary before execution
- User confirmation prompt before placing order
- Structured success and failure messages

---

## Project Structure

```

trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│
├── logs/
│   └── app.log
│
├── cli.py
├── requirements.txt
├── README.md
├── .env
├── .gitignore

```

---

## Setup Instructions

### 1. Clone the Repository

```

git clone https://github.com/Vinu-bhandary/trading_bot
cd trading_bot

```

### 2. Create Virtual Environment

```

python -m venv venv
venv\Scripts\activate

```

### 3. Install Dependencies

```

pip install -r requirements.txt

```

### 4. Configure API Credentials

Create a `.env` file in the project root:

```

BINANCE_API_KEY=your_api_key_here
BINANCE_SECRET_KEY=your_secret_key_here

```

These keys must be generated from Binance Demo Futures.

---

## Usage

### Option 1: Full Argument Mode

Example MARKET order:

```

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002

```

Example LIMIT order:

```

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.002 --price 100000

```

---

### Option 2: Interactive Mode

Run without arguments:

```

python cli.py

```

The CLI will prompt for required inputs and ask for confirmation before placing the order.

---

## Output

The application prints:

- Order request summary
- Order response details
- Order ID
- Status
- Executed quantity
- Average price (if available)
- Success or failure message

---

## Logging

All API activity and errors are logged to:

```

logs/app.log

```

Logs include:

- Order placement attempts
- API responses
- Error messages
- Validation failures

You can see the logs [here](https://github.com/Vinu-bhandary/trading_bot/tree/main/logs)

---

## Error Handling

The application handles:

- Invalid symbol format
- Invalid order side
- Invalid order type
- Missing price for LIMIT orders
- API errors
- Network failures
- Missing API credentials

---

## Assumptions

- The Binance Demo Futures environment is used.
- Minimum order notional requirements are enforced by the exchange.
- Only USDT-M futures symbols are supported.

---

## Notes

- API credentials are loaded securely using environment variables.
- `.env` is excluded from version control.
- The project follows separation of concerns between:
  - CLI layer
  - Client/API layer
  - Validation layer
  - Logging configuration