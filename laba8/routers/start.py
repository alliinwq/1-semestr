from aiogram import Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message

router = Router()


@router.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "Привіт! Це гра «Хто я?».\n\n"
        "Я загадаю персонажа, а ти повинна його вгадати.\n\n"
        "Команди:\n"
        "/play — почати гру\n"
        "/rules — правила\n"
        "/stop — завершити гру"
    )


@router.message(Command("rules"))
async def rules(message: Message):
    await message.answer(
        "Правила гри:\n\n"
        "1. Натисни /play.\n"
        "2. Бот загадає персонажа.\n"
        "3. Став запитання за допомогою кнопок.\n"
        "4. Натисни «Вгадати персонажа».\n"
        "5. Напиши ім'я персонажа.\n\n"
        "Якщо не знаєш відповідь, натисни /stop."
    )
