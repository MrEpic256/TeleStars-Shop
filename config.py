import os

# Bot configuration
BOT_TOKEN = os.environ['BOT_TOKEN']
ADMIN_IDS = [12345]  # Replace with actual admin IDs

# Item definitions
ITEMS = {
    "shield": {
        "name": "🛡️ Броня 6 лвл",
        "price": 15,
        "description": "Міцна броня 6-го рівня"
    },
    "helmet": {
        "name": "🪖 Шолом 6 лвл",
        "price": 15,
        "description": "Надійний шолом 6-го рівня"
    },
    "mk14": {
        "name": "🔫 МК-14 вищого якості",
        "price": 15,
        "description": "Потужна зброя вищої якості"
    },
    "backpack": {
        "name": "🎒 Рюкзак 3 лвл",
        "price": 12,
        "description": "Місткий рюкзак 3-го рівня"
    },
    "medkit": {
        "name": "🏥 Аптечка",
        "price": 8,
        "description": "Повністю відновлює здоров'я"
    },
    "scope": {
        "name": "🎯 Приціл 4x",
        "price": 10,
        "description": "Оптичний приціл з 4-кратним збільшенням"
    },
    "ammo": {
        "name": "🎯 Набої 5.56",
        "price": 5,
        "description": "Комплект набоїв калібру 5.56"
    },
    "grenade": {
        "name": "💣 Граната",
        "price": 7,
        "description": "Осколочна граната"
    }
}
