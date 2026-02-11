import asyncio
import json
import logging
import os
from datetime import datetime

from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import Message
from bs4 import BeautifulSoup
import aiohttp

API_TOKEN = ""
JSON_FILE = ""
CHECK_INTERVAL = 60

logging.basicConfig(level=logging.INFO)

bot = Bot(token=API_TOKEN)
dp = Dispatcher()


def load_data():
    if not os.path.exists(JSON_FILE):
        return {}
    try:
        with open(JSON_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {}


def save_data(data):
    with open(JSON_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


async def get_price(url: str):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }

    async with aiohttp.ClientSession() as session:
        try:
            async with session.get(url, headers=headers) as response:
                if response.status != 200:
                    return None
                html = await response.text()
        except Exception as e:
            logging.error(f"Connection error: {e}")
            return None

    soup = BeautifulSoup(html, "html.parser")

    price_tag = soup.find("p", class_="price_color")

    if price_tag:
        price_text = price_tag.text.replace("£", "").replace("$", "").strip()
        try:
            return float(price_text)
        except ValueError:
            return None
    return None


@dp.message(Command("start"))
async def cmd_start(message: Message):
    await message.answer(
        "Price Tracker Bot started.\n"
        "Send me a link to a book from books.toscrape.com to start tracking."
    )


@dp.message(F.text.contains("http"))
async def add_url(message: Message):
    url = message.text.strip()
    user_id = str(message.from_user.id)

    msg = await message.answer("Checking URL...")

    current_price = await get_price(url)

    if current_price is None:
        await msg.edit_text("Error: Could not fetch price. Please check the URL.")
        return

    data = load_data()

    if user_id not in data:
        data[user_id] = []

    item = {
        "url": url,
        "start_price": current_price,
        "last_price": current_price,
        "added_at": str(datetime.now())
    }
    data[user_id].append(item)
    save_data(data)

    await msg.edit_text(f"Tracking started! Current price: {current_price}")


@dp.message(Command("list"))
async def cmd_list(message: Message):
    user_id = str(message.from_user.id)
    data = load_data()

    if user_id not in data or not data[user_id]:
        await message.answer("Tracking list is empty.")
        return

    text = "Your Items:\n"
    for i, item in enumerate(data[user_id], 1):
        text += f"{i}. Price: {item['last_price']} (Start: {item['start_price']})\nLink: {item['url']}\n\n"

    await message.answer(text)


async def price_monitor_task():
    while True:
        await asyncio.sleep(CHECK_INTERVAL)

        logging.info("Running price check task...")
        data = load_data()
        is_changed = False

        for user_id, items in data.items():
            for item in items:
                new_price = await get_price(item["url"])

                if new_price and new_price != item["last_price"]:
                    old_price = item["last_price"]
                    item["last_price"] = new_price
                    is_changed = True

                    try:
                        await bot.send_message(
                            chat_id=user_id,
                            text=f"Price Alert!\n"
                                 f"Old Price: {old_price} -> New Price: {new_price}\n"
                                 f"Link: {item['url']}"
                        )
                    except Exception as e:
                        logging.error(f"Failed to send alert to {user_id}: {e}")

        if is_changed:
            save_data(data)


async def main():
    asyncio.create_task(price_monitor_task())
    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass