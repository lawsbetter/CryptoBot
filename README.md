# 🪙 Crypto Price Checker Bot

A simple and efficient Telegram bot built with **Aiogram 3.x** that fetches real-time cryptocurrency prices using the Binance API.

## ✨ Features

* **Real-time Data:** Get current prices for BTC, ETH, and USDT directly from Binance.
* **Inline Interface:** Smooth navigation using inline keyboards (no messy text commands).
* **Modular Architecture:** Clean code structure with separated handlers, keyboards, and logic.
* **Asynchronous:** Built on `aiogram`, making it fast and responsive.

## 🛠 Tech Stack

* **Language:** Python 3.10+
* **Framework:** [Aiogram 3.x](https://docs.aiogram.dev/)
* **API:** [Binance Public API](https://binance-docs.github.io/apidocs/spot/en/)
* **HTTP Client:** `requests`

## 🚀 Getting Started

### 1. Clone the Repo

```bash
git clone https://github.com/yourusername/crypto-bot.git
cd crypto-bot

```

### 2. Install Dependencies

```bash
pip install aiogram requests

```

### 3. Configuration

Locate your config files in the `config/` directory:

* Set your `TOKEN` in `bot_config.py`.
* Adjust the tracked cryptocurrencies in `cryptos.py`.
* Change the base currency (e.g., USD, EUR) in `currency.py`.

### 4. Run the Bot

```bash
python main.py

```

## 📂 Project Structure

```text
├── config/             # Bot tokens and crypto lists
├── handlers/           # Command and callback handlers
├── keyboards/          # Inline keyboard builders
├── modules/            # API logic (Binance integration)
├── callbacks.py          # CallbackData factory classes
└── main.py             # Entry point

```

## 🤖 Usage

1. Send `/start` to the bot.
2. Click the **"🪙 Cryptos"** button.
3. Select your preferred coin from the list.
4. View the live price and use the **"🔙 Back"** button to check another one.

---

*Disclaimer: This bot is for educational purposes. Always double-check financial data before making investment decisions.*
