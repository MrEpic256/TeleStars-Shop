import os

# Bot configuration
BOT_TOKEN = os.environ['BOT_TOKEN']
OWNER_ID = int(os.environ['OWNER_TELEGRAM_ID'])  # Using actual owner ID from environment
ADMIN_IDS = [12345]  # Replace with actual admin IDs

# Item definitions
ITEMS = {
    "shield": {
        "name": "🛡️ Броня 6 лвл",
        "price": 17,
        "description": "Міцна броня 6-го рівня"
    },
    "helmet": {
        "name": "🪖 Шолом 6 лвл",
        "price": 17,
        "description": "Надійний шолом 6-го рівня"
    },
    "mk14": {
        "name": "🔫 МК-14 вищого якості",
        "price": 17,
        "description": "Потужна зброя вищої якості"
    }
}
