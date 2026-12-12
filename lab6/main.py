from decorator import check_length


@check_length
def short_greeting(name: str) -> str:
    return f"Привіт, {name}"


@check_length
def long_greeting(name: str) -> str:
    return f"Вітаю тебе, {name}, у нашій системі!"


if __name__ == "__main__":
    res1 = short_greeting("Олег")
    print("Результат 1:", res1)
    print("-" * 30)
    res2 = long_greeting("Олександре")
    print("Результат 2:", res2)