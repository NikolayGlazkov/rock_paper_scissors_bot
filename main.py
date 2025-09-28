import os
from aiogram import Dispatcher, Bot, F
from aiogram.filters import CommandStart
from aiogram.enums import PollType
from aiogram.types import (
    KeyboardButton,
    KeyboardButtonPollType,
    Message,
    ReplyKeyboardMarkup,
)
from aiogram.types import PollAnswer
from aiogram.utils.keyboard import ReplyKeyboardBuilder
from config.config import Config, load_config
import logging

config: Config = load_config()
logging.basicConfig(level=logging.getLevelName(level=config.log.level),
        format=config.log.format,)

bot = Bot(token=config.bot.token)
dp = Dispatcher()
# Инициализируем билдер

keyboard: list[list[KeyboardButton]] = [
    [KeyboardButton(text=str(i)) for i in range(1, 8)]
]

# Создаем объект клавиатуры, добавляя в него кнопки
my_keyboard = ReplyKeyboardMarkup(
    keyboard=keyboard,
    resize_keyboard=True
)
# Этот хэндлер будет срабатывать на команду "/start"
# и отправлять в чат клавиатуру
@dp.message(CommandStart())
async def process_start_command(message: Message):
    await message.answer(
        text='Вот такая получается клавиатура',
        reply_markup=my_keyboard
    )

if __name__ == '__main__':
    dp.run_polling(bot)