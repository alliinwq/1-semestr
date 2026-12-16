import random

# Ознаки:
# human — людина?
# female — жінка?
# alive — зараз живий?
# fictional — вигаданий персонаж?
# movie — пов'язаний з фільмом?
# ukraine — пов'язаний з Україною?
CHARACTERS = {
    "Шерлок Холмс": {
        "human": True,
        "female": False,
        "alive": False,
        "fictional": True,
        "movie": True,
        "ukraine": False,
    },
    "Клеопатра": {
        "human": True,
        "female": True,
        "alive": False,
        "fictional": False,
        "movie": False,
        "ukraine": False,
    },
    "Альберт Ейнштейн": {
        "human": True,
        "female": False,
        "alive": False,
        "fictional": False,
        "movie": False,
        "ukraine": False,
    },
    "Бетмен": {
        "human": True,
        "female": False,
        "alive": True,
        "fictional": True,
        "movie": True,
        "ukraine": False,
    },
    "Фріда Кало": {
        "human": True,
        "female": True,
        "alive": False,
        "fictional": False,
        "movie": False,
        "ukraine": False,
    },
    "Дарт Вейдер": {
        "human": True,
        "female": False,
        "alive": False,
        "fictional": True,
        "movie": True,
        "ukraine": False,
    },
    "Ілон Маск": {
        "human": True,
        "female": False,
        "alive": True,
        "fictional": False,
        "movie": False,
        "ukraine": False,
    },
    "Леонардо да Вінчі": {
        "human": True,
        "female": False,
        "alive": False,
        "fictional": False,
        "movie": False,
        "ukraine": False,
    },
    "Кіт у чоботях": {
        "human": False,
        "female": False,
        "alive": True,
        "fictional": True,
        "movie": True,
        "ukraine": False,
    },
    "Марія Кюрі": {
        "human": True,
        "female": True,
        "alive": False,
        "fictional": False,
        "movie": False,
        "ukraine": False,
    },
    "Людина-павук": {
        "human": True,
        "female": False,
        "alive": True,
        "fictional": True,
        "movie": True,
        "ukraine": False,
    },
    "Тарас Шевченко": {
        "human": True,
        "female": False,
        "alive": False,
        "fictional": False,
        "movie": False,
        "ukraine": True,
    },
}

QUESTIONS = {
    "q_human": ("Я людина?", "human"),
    "q_female": ("Я жінка?", "female"),
    "q_alive": ("Я зараз живий / існую?", "alive"),
    "q_fictional": ("Я вигаданий персонаж?", "fictional"),
    "q_movie": ("Я з фільму або мультфільму?", "movie"),
    "q_ukraine": ("Я пов'язаний з Україною?", "ukraine"),
}

games: dict[int, dict] = {}


def start_game(user_id: int) -> None:
    hero = random.choice(list(CHARACTERS.keys()))
    games[user_id] = {"hero": hero, "step": "playing", "questions": 0}


def get_game(user_id: int) -> dict | None:
    return games.get(user_id)


def answer_question(user_id: int, q_key: str) -> str:
    game = games.get(user_id)
    if not game:
        return "Спочатку натисни /play, щоб почати гру."

    _, field = QUESTIONS[q_key]
    value = CHARACTERS[game["hero"]][field]
    game["questions"] += 1
    return "Так!" if value else "Ні."


def finish_game(user_id: int) -> tuple[str, int] | None:
    game = games.pop(user_id, None)
    if not game:
        return None
    return game["hero"], game["questions"]