# Telegram Word Bot

My first Telegram bot, written in Python with [aiogram](https://docs.aiogram.dev/) 3. It greets the user, sends a random English word with its Russian translation, and echoes any other text message.

## Commands

| Command | What it does |
|---|---|
| /start | Greets the user and shows how to use the bot |
| /word | Sends a random English word with its translation |

## Run locally

~~~bash
git clone https://github.com/mironshoxsayfullaev2010-a11y/telegram-bot.git
cd telegram-bot
pip install -r requirements.txt
cp .env.example .env     # then put your bot token into .env
python bot.py
~~~

Get a token from [@BotFather](https://t.me/BotFather). The token is read from the BOT_TOKEN environment variable and is never stored in the code. The .env file is ignored by Git.

## Stack

Python · aiogram 3 · python-dotenv

## Ideas for next steps

- [ ] Load words from a JSON file or a database
- [ ] Add a quiz mode with answer checking
- [ ] Track each user's progress
