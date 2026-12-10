import asyncio
import logging
import os
import random

from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
from dotenv import load_dotenv

load_dotenv()
logging.basicConfig(level=logging.INFO)

# The token is read from the environment (see .env.example), never stored in code.
API_TOKEN = os.getenv("BOT_TOKEN")
if not API_TOKEN:
    raise RuntimeError("BOT_TOKEN is not set. Copy .env.example to .env and add your token.")

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# Word list (you can extend it)
words = [
    ("apple", "яблоко"),
    ("book", "книга"),
    ("run", "бежать"),
    ("happy", "счастливый"),
    ("beautiful", "красивый"),
]


@dp.message(Command("start"))
async def start_handler(message: Message):
    await message.answer(
        "Привет! Я твой первый Telegram-бот 🤖\n"
        "Напиши /word, чтобы получить случайное английское слово."
    )


@dp.message(Command("word"))
async def word_handler(message: Message):
    word, translation = random.choice(words)
    await message.answer(f"Слово: <b>{word}</b> — {translation}", parse_mode="HTML")


@dp.message()
async def echo_handler(message: Message):
    if message.text:
        await message.answer(f"Ты написал: {message.text}")


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
