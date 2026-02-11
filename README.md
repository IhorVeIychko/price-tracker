# Async Price Tracker Bot

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Aiogram](https://img.shields.io/badge/Aiogram-3.x-blue)
![AsyncIO](https://img.shields.io/badge/AsyncIO-Enabled-green)

An asynchronous Telegram bot designed to monitor product prices on e-commerce websites. The system allows users to subscribe to price updates and receive real-time notifications when changes occur.

## Features

- **URL Parsing:** Extracts product price data from supported websites using BeautifulSoup.
- **Real-time Monitoring:** Implements a background worker using `asyncio` to periodically check for price fluctuations.
- **User Notifications:** Sends automated alerts via Telegram upon price changes.
- **Data Persistence:** Stores user subscriptions and price history in a local JSON structure.
- **Asynchronous Architecture:** Built on top of `aiogram` and `aiohttp` for non-blocking I/O operations.

## Tech Stack

- **Language:** Python 3.10+
- **Framework:** Aiogram 3.x
- **HTTP Client:** Aiohttp
- **Parser:** BeautifulSoup4
- **Storage:** JSON

## Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/price-tracker-bot.git](https://github.com/your-username/price-tracker-bot.git)
    cd price-tracker-bot
    ```

2.  **Create a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configuration:**
    Open `main.py` and set your Telegram Bot Token:
    ```python
    API_TOKEN = "YOUR_TOKEN_HERE"
    ```

5.  **Run the bot:**
    ```bash
    python main.py
    ```

## Usage

1.  Start the bot with `/start`.
2.  Send a product link from `books.toscrape.com`.
3.  The bot will track the price and notify you if it changes.
4.  Use `/list` to view all tracked items.

## Contact

- **Email:** your.email@example.com
- **LinkedIn:** [Your Profile Link]