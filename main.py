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

<<<<<<< HEAD
    return random.choice(names)

def roll_dice(sides):
    return random.randint(1, sides)
=======
    return random.choice(names)
>>>>>>> features

def assign_stats():
    stats = {
        "Сила": roll_dice(6) + roll_dice(6) + roll_dice(6),
        "Ловкость": roll_dice(6) + roll_dice(6) + roll_dice(6),
        "Телосложение": roll_dice(6) + roll_dice(6) + roll_dice(6),
        "Интеллект": roll_dice(6) + roll_dice(6) + roll_dice(6),
        "Мудрость": roll_dice(6) + roll_dice(6) + roll_dice(6),
        "Харизма": roll_dice(6) + roll_dice(6) + roll_dice(6)
    }

    return stats