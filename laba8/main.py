import asyncio
import os
from aiogram import Bot, Dispatcher
from dotenv import load_dotenv
from routers import game_router, start_router


async def main() -> None:
    load_dotenv()
    token = os.getenv("BOT_TOKEN")

    if not token:
        raise ValueError("Не знайдено BOT_TOKEN! Перевір файл .env.")

    bot = Bot(token=token)
    dp = Dispatcher()

    dp.include_router(start_router)
    dp.include_router(game_router)

    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())