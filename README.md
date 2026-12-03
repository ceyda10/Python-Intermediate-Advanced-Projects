# Crypto Currency Tracker

A lightweight Python script that fetches live cryptocurrency prices via the CoinGecko API, compares them against user-defined target prices, and logs historical data with timestamps.

## Features

- **Live Price Tracking:** Fetches real-time prices for configured cryptocurrencies (e.g., Bitcoin, Ethereum) in TRY.
- **Target Price Alerts:** Compares current market prices against targets set in `config.json` and triggers terminal alerts when targets are reached.
- **Price History Logging:** Automatically records every check with a timestamp into `history.json`.
- **Automated Loop & Safe Exit:** Runs continuously at set intervals (default: 60 seconds) and supports clean termination via `Ctrl + C`.
- **Path-Independent Execution:** Uses dynamic file paths (`os.path`) so the script runs reliably from any working directory.

## Project Structure

```text
crypto-currency-tracker/
├── tracker.py      # Main script for API requests, alerts, and logging
├── config.json     # User configuration (coins, currency, target prices)
└── history.json    # Auto-generated price history log