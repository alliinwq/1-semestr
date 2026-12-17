import asyncio
import os

from aiogram import Bot, Dispatcher
from dotenv import load_dotenv

from routers import start_router, game_router


async def main():
    load_dotenv()

    token = os.getenv("BOT_TOKEN")

    if not token:
        print("Не знайдено токен бота!")
        return

    bot = Bot(token=token)
    dp = Dispatcher()

    dp.include_router(start_router)
    dp.include_router(game_router)

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
