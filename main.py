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
=======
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
<<<<<<< HEAD
>>>>>>> features

def generate_class():
    classes = [
        "Воин",
        "Маг",
        "Плут",
        "Жрец",
        "Паладин",
        "Следопыт",
        "Бард",
        "Варвар"
    ]

    return random.choice(classes)
=======


def calculate_modifier(stat_value):
    return (stat_value - 10) // 2
>>>>>>> features

def generate_backstory():
    beginnings = [
        "Родился в маленькой деревне",
        "Вырос среди кочевников",
        "Был учеником известного мага",
        "Потерял память после пьянки",
        "Когда-то служил королевской армии",
        "С детства мечтал о приключениях"
    ]

    endings = [
        "и теперь ищет древние сокровища.",
        "и поклялся отомстить гильдии наёмников.",
        "но однажды решил изменить свою судьбу.",
        "и надеется раскрыть старую тайну.",
        "и мечтает стать настоящей легендой.",
        "и теперь путешествует в поисках ответов."
    ]

    return f"{random.choice(beginnings)} {random.choice(endings)}"