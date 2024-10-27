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
    }
}
