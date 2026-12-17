import random

CHARACTERS = {
    "Шерлок Холмс": {
        "human": True,
        "female": False,
        "alive": False,
        "fictional": True,
        "movie": True,
        "ukraine": False
    },
    "Клеопатра": {
        "human": True,
        "female": True,
        "alive": False,
        "fictional": False,
        "movie": False,
        "ukraine": False
    },
    "Альберт Ейнштейн": {
        "human": True,
        "female": False,
        "alive": False,
        "fictional": False,
        "movie": False,
        "ukraine": False
    },
    "Бетмен": {
        "human": True,
        "female": False,
        "alive": True,
        "fictional": True,
        "movie": True,
        "ukraine": False
    },
    "Фріда Кало": {
        "human": True,
        "female": True,
        "alive": False,
        "fictional": False,
        "movie": False,
        "ukraine": False
    },
    "Дарт Вейдер": {
        "human": True,
        "female": False,
        "alive": False,
        "fictional": True,
        "movie": True,
        "ukraine": False
    },
    "Ілон Маск": {
        "human": True,
        "female": False,
        "alive": True,
        "fictional": False,
        "movie": False,
        "ukraine": False
    },
    "Леонардо да Вінчі": {
        "human": True,
        "female": False,
        "alive": False,
        "fictional": False,
        "movie": False,
        "ukraine": False
    },
    "Кіт у чоботях": {
        "human": False,
        "female": False,
        "alive": True,
        "fictional": True,
        "movie": True,
        "ukraine": False
    },
    "Марія Кюрі": {
        "human": True,
        "female": True,
        "alive": False,
        "fictional": False,
        "movie": False,
        "ukraine": False
    },
    "Людина-павук": {
        "human": True,
        "female": False,
        "alive": True,
        "fictional": True,
        "movie": True,
        "ukraine": False
    },
    "Тарас Шевченко": {
        "human": True,
        "female": False,
        "alive": False,
        "fictional": False,
        "movie": False,
        "ukraine": True
    }
}

QUESTIONS = {
    "Я людина?": "human",
    "Я жінка?": "female",
    "Я зараз живий / існую?": "alive",
    "Я вигаданий персонаж?": "fictional",
    "Я з фільму або мультфільму?": "movie",
    "Я пов'язаний з Україною?": "ukraine"
}

games = {}


def start_game(user_id):
    hero = random.choice(list(CHARACTERS.keys()))

    games[user_id] = {
        "hero": hero,
        "questions": 0,
        "guess": False
    }


def get_game(user_id):
    return games.get(user_id)


def answer_question(user_id, question):
    game = games[user_id]
    hero = game["hero"]

    field = QUESTIONS[question]
    answer = CHARACTERS[hero][field]

    game["questions"] += 1

    if answer:
        return "Так!"
    else:
        return "Ні."


def finish_game(user_id):
    if user_id not in games:
        return None

    game = games.pop(user_id)

    return game["hero"], game["questions"]
