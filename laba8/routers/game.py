from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import (
    Message,
    KeyboardButton,
    ReplyKeyboardMarkup,
    ReplyKeyboardRemove
)

from game_logic import (
    start_game,
    get_game,
    answer_question,
    finish_game,
    QUESTIONS
)

router = Router()

BTN_GUESS = "Вгадати персонажа"

BTN_STOP = "Здатися (/stop)"

keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Я людина?"),
         KeyboardButton(text="Я жінка?")],

        [KeyboardButton(text="Я зараз живий / існую?"),
         KeyboardButton(text="Я вигаданий персонаж?")],

        [KeyboardButton(text="Я з фільму або мультфільму?"),
         KeyboardButton(text="Я пов'язаний з Україною?")],

        [KeyboardButton(text=BTN_GUESS),
         KeyboardButton(text=BTN_STOP)]
    ],
    resize_keyboard=True
)


@router.message(Command("play"))
async def play(message: Message):
    start_game(message.from_user.id)

    await message.answer(
        "Я загадав персонажа!\n"
        "Став запитання та спробуй його вгадати.",
        reply_markup=keyboard
    )


@router.message(Command("stop"))
async def stop(message: Message):
    result = finish_game(message.from_user.id)

    if result is None:
        await message.answer(
            "Немає активної гри. Натисни /play.",
            reply_markup=ReplyKeyboardRemove()
        )
        return

    hero, count = result

    await message.answer(
        f"Це був персонаж: {hero}!\n"
        f"Кількість запитань: {count}",
        reply_markup=ReplyKeyboardRemove()
    )


@router.message(F.text)
async def game_message(message: Message):
    user_id = message.from_user.id
    text = message.text
    game = get_game(user_id)

    if text == BTN_STOP:
        await stop(message)
        return

    if not game:
        await message.answer("Спочатку натисни /play.")
        return

    if text in QUESTIONS:
        answer = answer_question(user_id, text)
        await message.answer(answer)
        return

    if text == BTN_GUESS:
        game["guess"] = True
        await message.answer("Напиши ім'я персонажа.")
        return

    if game["guess"]:
        hero = game["hero"]

        if text.strip().lower() == hero.lower():
            result = finish_game(user_id)

            await message.answer(
                f"Правильно! Це {hero}!\n"
                f"Кількість запитань: {result[1]}",
                reply_markup=ReplyKeyboardRemove()
            )
        else:
            game["guess"] = False

            await message.answer(
                "Неправильно! Продовжуй ставити запитання."
            )

        return

    await message.answer(
        "Обирай запитання з кнопок або натисни «Вгадати персонажа»."
    )
