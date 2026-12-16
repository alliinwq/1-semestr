from aiogram import Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message

router = Router(name="start_router")


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    await message.answer(
        "Привіт! Це гра <b>«Хто я?»</b>.\n"
        "Я загадаю персонажа, але <b>не скажу</b>, хто це.\n"
        "Тисни питання, вгадуй і спробуй розгадати себе!\n\n"
        "Команди:\n"
        "/play — почати новий раунд\n"
        "/rules — як грати\n"
        "/stop — здатися і дізнатися, хто це був",
        parse_mode="HTML",
    )


@router.message(Command("rules"))
async def cmd_rules(message: Message) -> None:
    await message.answer(
        "<b>Як грати:</b>\n"
        "1. Натисни /play — бот таємно вибере персонажа.\n"
        "2. Натискай кнопки з питаннями (або пиши свої запитання).\n"
        "3. Коли будеш готова — натисни <b>«Вгадати»</b> і напиши ім'я персонажа.\n"
        "4. Якщо не вийшло — тисни /stop, і бот скаже відповідь.",
        parse_mode="HTML",
    )