import os
import telebot
from dotenv import load_dotenv


def main():
    load_dotenv()
    token = os.getenv("BOT_TOKEN")

    if not token:
        raise ValueError("Немає токена! Перевір файл .env (змінна BOT_TOKEN).")

    bot = telebot.TeleBot(token)

    @bot.message_handler(commands=["start"])
    def pryvitannya(povidomlennya):
        bot.send_message(
            povidomlennya.chat.id,
            "Привіт! Я ехо-бот. Напиши щось.",
        )

    @bot.message_handler(content_types=["text"])
    def eho(povidomlennya):
        bot.send_message(povidomlennya.chat.id, povidomlennya.text)

    print("Бот працює!")
    bot.polling(none_stop=True)


if __name__ == "__main__":
    main()