from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import KeyboardButton, Message, ReplyKeyboardMarkup, ReplyKeyboardRemove
from game_logic import answer_question, finish_game, get_game, start_game

router = Router(name="game_router")

BTN_HUMAN = "Я людина?"
BTN_FEMALE = "Я жінка?"
BTN_ALIVE = "Я зараз живий / існую?"
BTN_FICTIONAL = "Я вигаданий персонаж?"
BTN_MOVIE = "Я з фільму або мультфільму?"
BTN_UKRAINE = "Я пов'язаний з Україною?"
BTN_GUESS = "Вгадати персонажа"
BTN_GIVE_UP = "Здатися (/stop)"

QUESTION_MAP = {
    BTN_HUMAN: "q_human",
    BTN_FEMALE: "q_female",
    BTN_ALIVE: "q_alive",
    BTN_FICTIONAL: "q_fictional",
    BTN_MOVIE: "q_movie",
    BTN_UKRAINE: "q_ukraine",
}


def game_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=BTN_HUMAN), KeyboardButton(text=BTN_FEMALE)],
            [KeyboardButton(text=BTN_ALIVE), KeyboardButton(text=BTN_FICTIONAL)],
            [KeyboardButton(text=BTN_MOVIE), KeyboardButton(text=BTN_UKRAINE)],
            [KeyboardButton(text=BTN_GUESS), KeyboardButton(text=BTN_GIVE_UP)],
        ],
        resize_keyboard=True,
    )


@router.message(Command("play"))
async def cmd_play(message: Message) -> None:
    start_game(message.from_user.id)
    await message.answer(
        "Персонажа загадано! Я тримаю його в секреті.\n"
        "Обирай запитання з кнопок нижче, щоб звузити коло:",
        reply_markup=game_keyboard(),
    )


@router.message(Command("stop"))
async def cmd_stop(message: Message) -> None:
    result = finish_game(message.from_user.id)
    if not result:
        await message.answer("Зараз немає активної гри. Натисни /play.", reply_markup=ReplyKeyboardRemove())
        return

    hero, q_count = result
    await message.answer(
        f"Раунд завершено! Це був(-ла) <b>{hero}</b> (запитань: {q_count}).\n"
        "Хочеш ще раз? Тисни /play.",
        parse_mode="HTML",
        reply_markup=ReplyKeyboardRemove(),
    )


@router.message(F.text.in_(QUESTION_MAP.keys()))
async def handle_preset_question(message: Message) -> None:
    game = get_game(message.from_user.id)
    if not game:
        await message.answer("Спочатку натисни /play, щоб почати гру.")
        return

    reply = answer_question(message.from_user.id, QUESTION_MAP[message.text])
    await message.answer(reply)


@router.message(F.text == BTN_GUESS)
async def handle_guess_start(message: Message) -> None:
    game = get_game(message.from_user.id)
    if not game:
        await message.answer("Спочатку натисни /play, щоб почати гру.")
        return

    game["step"] = "guessing"
    await message.answer("Напиши одним повідомленням, хто ти на думку (наприклад: <i>Бетмен</i>):", parse_mode="HTML")


@router.message(F.text == BTN_GIVE_UP)
async def handle_give_up(message: Message) -> None:
    await cmd_stop(message)


@router.message(F.text)
async def handle_free_text(message: Message) -> None:
    game = get_game(message.from_user.id)
    if not game:
        await message.answer("Натисни /play, щоб почати гру.")
        return

    if game["step"] == "guessing":
        guess = message.text.strip().lower()
        hero = game["hero"]
        if guess == hero.lower():
            _, q_count = finish_game(message.from_user.id)
            await message.answer(
                f"Вгадала! Ти справді <b>{hero}</b>! Впоралась за {q_count} запитань.",
                parse_mode="HTML",
                reply_markup=ReplyKeyboardRemove(),
            )
        else:
            game["step"] = "playing"
            await message.answer(
                f"Ні, не <b>{message.text.strip()}</b>! Продовжуй ставити запитання.",
                parse_mode="HTML",
            )
        return

    game["questions"] += 1
    await message.answer("Цікаве запитання! Але я точно відповідаю на кнопки нижче. Спробуй їх або тисни «Вгадати персонажа».")