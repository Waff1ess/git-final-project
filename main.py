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


def calculate_modifier(stat_value):
    return (stat_value - 10) // 2



def format_character_card(name, race, char_class, stats, backstory):
    card = f"""
СЛУЧАЙНЫЙ ПЕРСОНАЖ

Имя: {name}
Раса: {race}
Класс: {char_class}

ХАРАКТЕРИСТИКИ:
"""

    for stat, value in stats.items():
        modifier = calculate_modifier(value)

        card += f"{stat}: {value} ({modifier:+d})\n"

    card += f"""
ПРЕДЫСТОРИЯ:
{backstory}

"""

    return card


def main():
    name = generate_name()
    race = generate_race()
    char_class = generate_class()
    stats = assign_stats()
    backstory = generate_backstory()

    character = format_character_card(
        name,
        race,
        char_class,
        stats,
        backstory
    )

    print(character)


if __name__ == "__main__":
    main()