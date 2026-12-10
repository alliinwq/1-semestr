from functools import wraps


def check_length(func):
    @wraps(func)
    async def wrapper(*args, **kwargs):
        try:
            result = await func(*args, **kwargs)

            if not isinstance(result, str):
                raise TypeError("Очікується рядок!")

            if len(result) > 10:
                await args[0].message.reply_text(
                    "Задовгий текст!"
                )

            return result

        except Exception as error:
            print("Помилка:", error)
            return ""

        finally:
            print("Перевірку завершено.")

    return wrapper
