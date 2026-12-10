import os

from dotenv import load_dotenv
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

from decorator import check_length


@check_length
async def answer(update, context):
    return update.message.text


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привіт! Напиши мені повідомлення."
    )


async def message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    result = await answer(update, context)

    if result:
        await update.message.reply_text(result)


def main():
    load_dotenv()

    try:
        token = os.getenv("BOT_TOKEN")

        if not token:
            raise ValueError("Немає токена!")

        bot = Application.builder().token(token).build()

        bot.add_handler(CommandHandler("start", start))
        bot.add_handler(
            MessageHandler(filters.TEXT & ~filters.COMMAND, message)
        )

        print("Бот працює!")
        bot.run_polling()

    except Exception as error:
        print("Помилка:", error)

    finally:
        print("Завершення роботи.")


if __name__ == "__main__":
    main()
