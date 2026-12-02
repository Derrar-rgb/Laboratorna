import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

# Включаем логирование, чтобы видеть ошибки в терминале
logging.basicConfig(level=logging.INFO)

# ВСТАВЬ СЮДА СВОЙ ТОКЕН ИЗ TELEGRAM (между кавычками)
TOKEN = '9020722737:AAFzepoU03U3qUcugumFW4ExjpjLmWfQvOk' 

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        f"Здравствуйте, {message.from_user.first_name}!\n"
        "Я бот транспортной компании Logistic Delivery.\n"
        "Введите маршрут доставки (например: Москва - Санкт-Петербург):"
    )

@dp.message()
async def handle_message(message: types.Message):
    # Здесь мы просто сохраняем текст, который пишет пользователь
    user_text = message.text
    await message.answer(
        f"Заявка принята!\n"
        f"Ваш маршрут: {user_text}\n\n"
        f"Менеджеру для анализа: http://127.0.0.1:8050/"
    )

if __name__ == "__main__":
    print("Бот запущен...")
    dp.run_polling(bot)