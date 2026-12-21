import random


def generate_name():
    names = [
        "Ариэль",
        "Торин",
        "Элвин",
        "Лиара",
        "Каэл",
        "Мира",
        "Дарион",
        "Элора"
    ]

    return random.choice(names)

def generate_race():
    races = [
        "Человек",
        "Эльф",
        "Дварф",
        "Полурослик",
        "Орк",
        "Гном",
        "Тифлинг"
    ]

    return random.choice(races)