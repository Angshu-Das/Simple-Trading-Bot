# 📊 Binance Futures Trading Bot (CLI)

## 🚀 Overview

This is a Command Line Interface (CLI) based trading bot that interacts with Binance Futures Testnet.

It allows users to:

* Place MARKET and LIMIT orders
* Automatically calculate minimum order quantity
* Check real-time order execution status

---

## 🛠️ Tech Stack

* Python
* Binance Futures API
* argparse (CLI handling)
* dotenv (API key management)

---

## ⚙️ Setup Instructions

### 1. Clone the repository

```bash
git clone <your-repo-link>
cd trading_bot
```

### 2. Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Setup .env file

Create a `.env` file:

```
API_KEY=your_api_key
API_SECRET=your_secret_key
BASE_URL=https://testnet.binancefuture.com
```

---

## ▶️ Usage

### MARKET ORDER

```bash
python cli.py --symbol BTCUSDT --side BUY --order-type MARKET
```

### MARKET ORDER (manual qty)

```bash
python cli.py --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.002
```

### LIMIT ORDER

```bash
python cli.py --symbol BTCUSDT --side BUY --order-type LIMIT --quantity 0.004 --price 65000
```

---

## 📊 Features

* Auto quantity calculation (minimum 100 USDT)
* Order validation
* Order status tracking (NEW / FILLED)
* Error handling

---

## ⚠️ Notes

* This project uses Binance Futures **Testnet**
* No real money is involved
* Some orders may stay in `NEW` state due to low liquidity

---

## 📌 Author

Angshu Das
