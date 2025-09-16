import logging
import random
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import Command

logging.basicConfig(level=logging.INFO)

API_TOKEN = "8334064053:AAEKEcCJQPi8MCu3V2wRu0YGHVnUEMpcLzQ"

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

# список слов (можно расширять)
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
        "Напиши /word чтобы получить случайное английское слово."
    )

@dp.message(Command("word"))
async def word_handler(message: Message):
    word, translation = random.choice(words)
    await message.answer(f"Слово: **{word}** — {translation}", parse_mode="Markdown")

@dp.message()
async def echo_handler(message: Message):
    await message.answer(f"Ты написал: {message.text}")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
