from functools import wraps


def check_length(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        if isinstance(result, str) and len(result) > 10:
            print("Задовгий текст!")
        return result

    return wrapper